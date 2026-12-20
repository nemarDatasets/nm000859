"""Helpers shared by the dataset modules: one EEG item = write + source numbers + units + copy check + sync."""
from __future__ import annotations

import csv
import hashlib
import json
import os

from .. import sync, writers
from ..verify import fingerprint


VOLT_TYPES = ('eeg', 'eog', 'ecg', 'emg', 'bio')   # channel types held in volts by MNE; others (misc, stim) have no MNE unit


def units_check(raw, seconds=60.0):
    """Per channel type over the first `seconds`, in microvolts (MNE holds volts): median |x|, 5-95 % of x, and two
    offset-free numbers (median |x - channel median| and median |first difference|), which separate DC offsets of
    DC-coupled amplifiers from the EEG fluctuation itself."""
    import numpy as np
    stop = min(raw.n_times, int(round(seconds * raw.info['sfreq'])))
    types = raw.get_channel_types()
    volt = [t for t in sorted(set(types)) if t in VOLT_TYPES]
    x = raw.get_data(picks=[i for i, k in enumerate(types) if k in VOLT_TYPES], start=0, stop=stop) if volt else None
    types = [k for k in types if k in VOLT_TYPES]
    out = {}
    for t in volt:
        v = x[[i for i, k in enumerate(types) if k == t]]
        fin = v[np.isfinite(v)]
        if not fin.size:
            continue
        dev = np.abs(v - np.nanmedian(v, axis=1, keepdims=True))
        dif = np.abs(np.diff(v, axis=1))
        out[t] = {'median_abs_uV': round(float(np.median(np.abs(fin))) * 1e6, 3),
                  'p5_uV': round(float(np.percentile(fin, 5)) * 1e6, 3),
                  'p95_uV': round(float(np.percentile(fin, 95)) * 1e6, 3),
                  'median_abs_dev_uV': round(float(np.nanmedian(dev)) * 1e6, 3),
                  'median_abs_diff_uV': round(float(np.nanmedian(dif)) * 1e6, 3)}
    return out


def line_noise(raw, seconds=120.0):
    """Mains frequency from the data: power in 49.5-50.5 Hz vs 59.5-60.5 Hz relative to the neighbouring 2-Hz bands, on
    the EEG channels of the first `seconds`. Returns (50|60|None, numbers). None when neither stands out 3x."""
    import numpy as np
    sf = raw.info['sfreq']
    if sf < 130:
        return None, {'reason': 'sampling rate below 130 Hz'}
    picks = [i for i, t in enumerate(raw.get_channel_types()) if t == 'eeg'] or list(range(len(raw.ch_names)))
    stop = min(raw.n_times, int(seconds * sf))
    x = raw.get_data(picks=picks, start=0, stop=stop)
    x = np.nan_to_num(x - x.mean(axis=1, keepdims=True))
    n = x.shape[1]
    if n < sf * 4:
        return None, {'reason': 'too short'}
    seg = int(sf * 4)
    k = n // seg
    p = np.zeros(seg // 2 + 1)
    for i in range(k):
        p += (np.abs(np.fft.rfft(x[:, i * seg:(i + 1) * seg] * np.hanning(seg), axis=1)) ** 2).sum(axis=0)
    f = np.fft.rfftfreq(seg, 1 / sf)

    def ratio(f0):
        pk = p[(f >= f0 - 0.5) & (f <= f0 + 0.5)].mean()
        nb = p[((f >= f0 - 3) & (f < f0 - 1)) | ((f > f0 + 1) & (f <= f0 + 3))].mean()
        return float(pk / nb) if nb > 0 else float('nan')
    r50, r60 = ratio(50.0), ratio(60.0)
    num = {'ratio_50': round(r50, 2), 'ratio_60': round(r60, 2)}
    if r50 >= 3 and r50 >= 3 * r60:
        return 50, num
    if r60 >= 3 and r60 >= 3 * r50:
        return 60, num
    return None, num


def decide_line(results):
    """results: [(50|60|None, numbers)]. 50 (or 60) when it is detected at least twice and the other value never."""
    v = [r for r, _ in results]
    for a, b in ((50, 60), (60, 50)):
        if v.count(a) >= 2 and v.count(b) == 0:
            return a
    return None


def sha256(path, skip=0):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        fh.seek(skip)
        while True:
            b = fh.read(16 << 20)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def edf_header_bytes(path):
    return int(open(path, 'rb').read(256)[184:192].decode('ascii').strip())


def eeg_item(ctx, raw, sub, task, ses=None, run=None, source=None, sidecar=None, fmt='auto', sync_filter=None,
             nirs_trial_types=None, tol=0.1, events=None, event_id=None, copy_of=None, channels_extra=None):
    """Write one EEG recording for the deposit's run (sub, ses, task, run) and record everything the check needs.
    copy_of: path of the source data file when the file is copied (EDF: data records after the header must be identical;
    BrainVision .eeg: whole file identical)."""
    r = ctx.run_of(sub, ses, run, task)
    stats = {'sfreq': float(raw.info['sfreq']), 'n_times': int(raw.n_times), 'ch_names': list(raw.ch_names),
             'fingerprint': fingerprint(raw), 'types': {t: raw.get_channel_types().count(t)
                                                        for t in sorted(set(raw.get_channel_types()))}}
    units = units_check(raw)
    lf, lfnum = line_noise(raw)
    units['line_noise'] = {'detected_hz': lf, **lfnum}
    files, edits = writers.write_eeg(raw, ctx.scratch, ctx.tree, sub, task, ses=ses, run=run, policy=ctx.policy,
                                     sidecar=sidecar, fmt=fmt, events=events, event_id=event_id,
                                     channels_extra=channels_extra)
    copy = None
    if copy_of:
        data = [f for f in files if f.endswith(('_eeg.edf', '_eeg.bdf', '_eeg.eeg'))][0]
        out = os.path.join(ctx.tree, data)
        if data.endswith(('.edf', '.bdf')):
            a, b = sha256(copy_of, edf_header_bytes(copy_of)), sha256(out, edf_header_bytes(out))
        else:
            a, b = sha256(copy_of), sha256(out)
        copy = {'data_bytes_equal': a == b}
        if a != b:
            raise RuntimeError(f'{data}: copied data differ from the source')
    ev = [f for f in files if f.endswith('_events.tsv')]
    n_ev, eeg_on = 0, []
    if ev:
        with open(os.path.join(ctx.tree, ev[0]), encoding='utf-8') as fh:
            for row in csv.DictReader(fh, delimiter='\t'):
                if row.get('onset') in ('n/a', ''):
                    continue
                n_ev += 1
                if sync_filter is None or sync_filter(row.get('trial_type', '')):
                    eeg_on.append(float(row['onset']))
    s = sync.align(eeg_on, ctx.nirs_onsets(r, nirs_trial_types), tol=tol)
    item = {'kind': 'EEG', 'sub': sub, 'ses': ses, 'task': task, 'run': run, 'source': source, 'files': files,
            'source_stats': stats, 'units': units, 'n_events': n_ev, 'sync': s, 'header_edits': edits,
            'copy_check': copy, 'nirs': r['snirf'], 'duration_s': round(stats['n_times'] / stats['sfreq'], 3)}
    ctx.report['items'].append(item)
    return item


def summarise(ctx):
    items = [i for i in ctx.report['items'] if i['kind'] == 'EEG']
    v = {}
    for i in items:
        v[i['sync']['verdict']] = v.get(i['sync']['verdict'], 0) + 1
    types = {}
    for i in items:
        for t, n in i['source_stats']['types'].items():
            types[t] = types.get(t, 0) + n

    def rng(key):
        m = sorted(i['units'].get('eeg', {}).get(key, float('nan')) for i in items)
        return (m[0], m[-1]) if m else (None, None)
    return {'n': len(items), 'subjects': len({i['sub'] for i in items}), 'sync': v, 'types': types,
            'hours': round(sum(i['duration_s'] for i in items) / 3600, 3),
            'eeg_median_abs_uV_range': rng('median_abs_uV'), 'eeg_median_abs_dev_uV_range': rng('median_abs_dev_uV'),
            'eeg_median_abs_diff_uV_range': rng('median_abs_diff_uV'),
            'copies_equal': sum(1 for i in items if (i.get('copy_check') or {}).get('data_bytes_equal')),
            'sfreqs': sorted({i['source_stats']['sfreq'] for i in items})}


def sync_sentence(s):
    order = ('shared', 'partial', 'none')
    return ', '.join(f"{s['sync'].get(k, 0)} {k}" for k in order if s['sync'].get(k))


def write_deposit_report(ctx, modality, extra=None):
    """code/modalities/<modality>_report.json: per-run numbers without checksums or dates (the deposit's text scans);
    source file names only when the deposit keeps source codes (no forbidden tokens)."""
    tok = f'{ctx.W}/conv/forbidden_tokens.txt'
    withhold = os.path.exists(tok) and any(line.strip() for line in open(tok))
    items = []
    for i in ctx.report['items']:
        if i['kind'] != modality:
            continue
        d = {k: i.get(k) for k in ('sub', 'ses', 'task', 'run', 'n_events', 'duration_s', 'units', 'sync')}
        d['files'] = [os.path.basename(f) for f in i['files']]
        d['source'] = 'withheld (pseudonymised source codes)' if withhold else i.get('source')
        d['sampling_frequency'] = i['source_stats']['sfreq'] if 'source_stats' in i else i.get('sfreq')
        d['n_samples'] = i['source_stats']['n_times'] if 'source_stats' in i else i.get('n_samples')
        d['channel_types'] = i['source_stats']['types'] if 'source_stats' in i else i.get('channel_types')
        d['copy_data_bytes_equal'] = (i.get('copy_check') or {}).get('data_bytes_equal')
        items.append(d)
    skipped = [{'reason': x['reason']} if withhold else x for x in ctx.report.get('skipped', [])]
    rep = {'modality': modality, 'date_policy': ctx.report.get('date_policy', {}).get('policy'),
           'line_noise_decision': ctx.report.get('line_noise_decision'), 'skipped': skipped,
           'summary': ctx.report.get('summary'), 'items': items}
    rep.update(extra or {})
    d = os.path.join(ctx.tree, 'code', 'modalities')
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, f'{modality.lower()}_report.json')
    with open(p, 'w', encoding='utf-8') as fh:
        json.dump(rep, fh, indent=1, ensure_ascii=False, default=str)
        fh.write('\n')
    return os.path.relpath(p, ctx.tree)
