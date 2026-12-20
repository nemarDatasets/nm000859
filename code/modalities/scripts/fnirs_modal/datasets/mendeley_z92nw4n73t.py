"""nm000859 / mendeley_z92nw4n73t (Phukhachee et al., Data in Brief): simultaneous EEG (EDF) during the fNIRS runs.

Release: S<nn>.edf (subjects recorded in one part) and S<nn>_part<k>.edf (two parts), one EDF per fNIRS run, plus
S<nn>[_part<k>]_annotations.txt (Annotation, Onset), Location.ced and Raw_EEG_channel_reference.xls.
Labels: subject code <nn> without leading zeros (the fNIRS config's subject_regex 'S0*(\d+)_') -> deposit label through the deposit's own sourcedata/subject_map.tsv; part <k> -> the
deposit's run-<k> (the fNIRS conversion took the run from '_Part<k>_' of the Hitachi exports); unsplit -> no run.
EDF files are copied (mne-bids), header anonymised by the deposit's date policy. The EDF signal labels are amplifier
inputs (A1..A30, A64); the release table Raw_EEG_channel_reference.xls maps them to 10-20 positions, and Location.ced
lists the same positions in the same order: both are required to agree, and the position goes into channels.tsv
'description' (the names stay those of the copied file). Every signal channel is EEG (the table lists no other kind;
its 'DC09 Trigger' input is the EDF+ annotation 'DC trigger 9').
"""
from __future__ import annotations

import csv
import os
import re
import sys

from .common import decide_line, eeg_item, line_noise, summarise, sync_sentence, write_deposit_report

TASK = 'motivation'
RX = re.compile(r'^S0*(\d+)(?:_part(\d+))?\.edf$')   # same code rule as the fNIRS config: subject_regex S0*(\d+)_


def ced_labels(path):
    with open(path, encoding='latin-1') as fh:
        rows = list(csv.reader(fh, delimiter='\t'))
    h = [c.strip().lower() for c in rows[0]]
    k = h.index('labels')
    return [r[k].strip() for r in rows[1:] if len(r) > k and r[k].strip()]


def xls_map(path):
    sys.path.insert(0, 'DATA_ROOT')
    import xlrd
    sh = xlrd.open_workbook(path).sheet_by_index(0)
    rows = [(str(sh.cell_value(r, 0)).strip(), str(sh.cell_value(r, 1)).strip()) for r in range(1, sh.nrows)]
    return rows


def read_txt_annotations(path):
    with open(path, encoding='latin-1') as fh:
        return [(float(r['Onset']), r['Annotation'].strip()) for r in csv.DictReader(fh, delimiter='\t')]


def edf_rates(path):
    """per-signal sampling rate from the EDF header (samples per record / record duration)."""
    h = open(path, 'rb').read(256)
    ns = int(h[252:256])
    dur = float(h[244:252])
    hh = open(path, 'rb').read(256 + 256 * ns)[256:]
    lab = [hh[i * 16:(i + 1) * 16].decode('latin-1').strip() for i in range(ns)]
    nsr = [int(hh[ns * 216 + i * 8:ns * 216 + (i + 1) * 8]) for i in range(ns)]
    return {lb: n / dur for lb, n in zip(lab, nsr) if lb != 'EDF Annotations'}


def convert(ctx):
    import mne
    mne.set_log_level('ERROR')
    rel = ctx.release
    ced = ced_labels(os.path.join(rel, 'Location.ced'))
    table = xls_map(os.path.join(rel, 'Raw_EEG_channel_reference.xls'))
    amap = {a: n for a, n in table if re.fullmatch(r'A\d+', a)}
    edfs = sorted(f for f in os.listdir(rel) if RX.match(f))
    ctx.report['source_files'] = len(edfs)
    plan = []
    for f in edfs:
        code, part = RX.match(f).groups()
        if code not in ctx.submap:
            ctx.report['skipped'].append({'source': f, 'reason': 'subject code not in the deposit subject map'})
            continue
        plan.append((f, ctx.submap[code], part))
    lf = [line_noise(mne.io.read_raw_edf(os.path.join(rel, f), preload=False, verbose=False)) for f, _, _ in plan[:3]]
    line = decide_line(lf)
    ctx.report['line_noise_decision'] = {'value': line, 'per_recording': [n for _, n in lf]}
    ev_cmp, rates_note = [], {}
    for f, sub, part in plan:
        src = os.path.join(rel, f)
        raw = mne.io.read_raw_edf(src, preload=False, verbose=False)
        names = list(raw.ch_names)
        if [amap.get(n, '?').lower() for n in names] != [c.lower() for c in ced]:
            raise ValueError(f'{f}: EDF labels, Raw_EEG_channel_reference.xls and Location.ced do not agree')
        rates = edf_rates(src)
        extra = {}
        for n in names:
            extra[n] = {'description': f'EEG electrode {amap[n]} (release table Raw_EEG_channel_reference.xls; '
                                       f'Location.ced {ced[names.index(n)]})'}
            if abs(rates[n] - raw.info['sfreq']) > 1e-6:
                extra[n]['sampling_frequency'] = rates[n]
                rates_note.setdefault(f, []).append((n, rates[n]))
        txt = os.path.join(rel, f[:-4] + '_annotations.txt')
        if os.path.exists(txt):
            a = read_txt_annotations(txt)
            b = list(zip(raw.annotations.onset, raw.annotations.description))
            same = len(a) == len(b) and all(abs(x[0] - y[0]) < 0.002 for x, y in zip(a, b))
            ev_cmp.append({'source': f, 'txt': len(a), 'edf': len(b), 'onsets_equal': same,
                           'labels': sorted({x[1] for x in a}) + sorted({y[1] for y in b})})
        eeg_item(ctx, raw, sub, TASK, run=part, source=f, copy_of=src, channels_extra=extra,
                 sidecar={'PowerLineFrequency': line if line else 'n/a', 'EEGReference': 'n/a',
                          'EEGPlacementScheme': '10-20 positions given in channels.tsv description (release table '
                                                'Raw_EEG_channel_reference.xls)'})
    ctx.report['annotation_txt_vs_edf'] = ev_cmp
    ctx.report['channel_rates_below_file_rate'] = rates_note
    s = summarise(ctx)
    ctx.report['summary'] = s
    write_deposit_report(ctx, 'EEG', {'annotation_txt_vs_edf': [{k: e[k] for k in ('txt', 'edf', 'onsets_equal')}
                                                                for e in ev_cmp],
                                      'channel_rates_below_file_rate': {k: v for k, v in rates_note.items()}})
    eq = sum(1 for e in ev_cmp if e['onsets_equal'])
    low = sum(len(v) for v in rates_note.values())
    section = f"""## EEG (added to this copy)

- {s['n']} EEG recordings of {s['subjects']} subjects were added under sub-*/eeg/: one EDF file per fNIRS run, copied from the release (S<nn>.edf and S<nn>_part<k>.edf; part <k> is run-<k> of the fNIRS files, and subjects recorded in one part have no run label, as in the fNIRS files). Total duration {s['hours']} h; sampling rate {', '.join(str(x) for x in s['sfreqs'])} Hz.
- The data records are the release's bytes (checked for all {s['copies_equal']} files). Only the EDF header was anonymised: patient field 'X X X X', recording field 'Startdate X X X X', start date and time set to the EDF 'unknown' value 01.01.85 00.00.00 (the fNIRS files of this copy carry no measurement date either).
- Channels keep the names of the EDF file (amplifier inputs A1-A30 and A64). The release table Raw_EEG_channel_reference.xls gives their 10-20 positions, which are in channels.tsv 'description'; Location.ced of the release lists the same positions in the same order. All {s['types'].get('eeg', 0) // max(s['n'], 1)} signal channels are EEG. {('In ' + str(len(rates_note)) + ' files, ' + str(low) + ' channel(s) are stored at a lower rate than the file rate (channels.tsv sampling_frequency; MNE resamples them when reading).') if low else ''}
- Units: microvolts as stated in the EDF headers (MNE reads volts). Median absolute EEG value per recording {s['eeg_median_abs_uV_range'][0]}-{s['eeg_median_abs_uV_range'][1]} microvolts; median absolute deviation from the channel median {s['eeg_median_abs_dev_uV_range'][0]}-{s['eeg_median_abs_dev_uV_range'][1]} microvolts (first 60 s), as expected for scalp EEG in microvolts.
- Events: the EDF+ annotations of each file ('DC trigger 9', the amplifier's trigger input DC09 in the release table), one events.tsv row per annotation. The release's *_annotations.txt files ('DC9') hold the same onsets for {eq} of {len(ev_cmp)} recordings.
- Sync with the fNIRS runs (EEG annotation onsets against the fNIRS events.tsv onsets of the same run, one constant offset per run, 0.1 s tolerance): {sync_sentence(s)}. Per-run offsets, matched events and clock drift are in code/modalities/eeg_report.json.
- PowerLineFrequency: {line if line else 'n/a'} ({'from the EEG spectrum, power at 50 vs 60 Hz in the first recordings' if line else 'the EEG spectrum of the first recordings did not settle it'}); EEGReference: not stated in the release (n/a).
"""
    replace = [('- Simultaneous EEG (EDF), preprocessed and saccade .mat files and the per-subject Sxx_type.xlsx epoch tables '
                'are not converted; they stay in the source release..',
                '- Preprocessed and saccade .mat files and the per-subject Sxx_type.xlsx epoch tables are not converted; they '
                "stay in the source release. The simultaneous EEG (EDF) is included (section 'EEG (added to this copy)').")]
    changes = (f"- Added EEG: {s['n']} EDF recordings ({s['subjects']} subjects, one per fNIRS run) under sub-*/eeg/, "
               "copied from the release with anonymised EDF headers; 10-20 positions of the amplifier inputs in channels.tsv; "
               "events from the EDF+ annotations; code/modalities/ (converter and per-run report); README section "
               "'EEG (added to this copy)'; dataset_description GeneratedBy entry for the conversion.")
    return {'modalities': ['EEG'], 'readme_section': section, 'readme_replace': replace, 'changes': changes,
            'proposed_name': None}   # the deposit name already says EEG-fNIRS
