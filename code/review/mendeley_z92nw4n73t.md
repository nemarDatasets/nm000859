VERDICT: FIX

# QA review: mendeley_z92nw4n73t (Hitachi ETG HBA csv -> SNIRF), snapshot 18aefc6924

## Summary
Sample-level conversion is exact (28/28 data_exact, time_equal, events equal), but subjects are wrong: the census
subject code came from the `_Part1_`/`_Part2_` token, so the 12 split subjects were merged into sub-01 (all Part1)
and sub-02 (all Part2). The release has 16 subjects (S01..S16), which matches the paper ("sixteen healthy adults"),
not 5. The gate compared against the same wrong census count (5), so it could not catch this. Fixable by config.

## Findings

### P0-1 Wrong subject/run assignment: 12 subjects merged into sub-01 / sub-02
- Evidence: 112 source csv = 28 groups x 4 (Probe1/2 x Oxy/Deoxy). Codes S02, S03, S04, S07 have one recording;
  S01, S05, S06, S08..S16 are split `_Part1_`/`_Part2_`. conv/subject_map.tsv has only codes 1,2,3,4,7 (rule
  `census` for all 28). sub-01 holds 12 runs (~16150 samples each = Part1 halves) and sub-02 holds 13 runs (S02
  32222 samples + 12 Part2 halves); S05, S06, S08..S16 do not appear as subjects.
- Impact: 24 recordings assigned to the wrong person; participants.tsv (5 rows; ages/sex then come from one
  arbitrary file per merged label, e.g. sub-02 age 21 while the S02 header says 22) and README counts are wrong.
- Fix (config): `subject_regex` `(?:^|/)S0*(\d+)_`, `run_regex` `_Part(\d+)_`, `subjects_expected` 16.
  Tested on the 112 source csv names: 16 subjects, 28 (subject, part) groups, 4 files each (the one file named
  `S06_Part1_HBA_Probe2_Oxy.csv` also matches).

### P2-2 Event codes undocumented; per-epoch type tables not used
- Evidence: trial_type values 1/2/3 (4000/3993/3985 events), no level descriptions in task-unknown_events.json.
  The source ships `Sxx_type.xlsx` (Epoch_ID -> Type FR/RR/RF ...) per subject, not mentioned.
- Fix: `events_note` giving the code meanings from the paper (doi:10.1016/j.dib.2024.110260) labelled as paper
  text, and a `known_gaps` line naming the Sxx_type.xlsx epoch tables.

### P2-3 Task label "unknown"
- Gate warning "task label unknown". Fix: `task` "motivation" (title: visual cognitive motivation study).

### P3-4 README boilerplate mentions HbT/MISC
- Only HbO/HbR exist here (types {'NIRSCWHBO','NIRSCWHBR'}); the Conversion paragraph still says "HbT as MISC".
  Harmless but untrue for this dataset; conditional text in dataset_text.py (NEEDS_CODE).

### P3-5 Device moving average / not converted items
- Headers state "Moving Average[s] 0.1" (export already smoothed). EEG EDF, preprocessed/saccade .mat and the
  head-model PDF are not converted; README lists them only by extension. Optional `known_gaps` lines.

## Checks performed
- Packet, gate report, conversion_report (28 records, n_times/source_files), subject_map.tsv, config.
- Source listing: S-codes and Part tokens counted; regexes of PROPOSED_CONFIG tested on all 112 csv names.
- Source header (S02 Probe1 Oxy): Sampling Period 0.1 s (fs 10 OK); wavelengths 695/830 but data are Hb
  (wavelength n/a correct); header holds name/date fields -> not carried (MeasurementDate unknown pattern as in
  sibling dataset; privacy report 0 findings).
- events.tsv trial_type counts over all runs; events total equals gate (11978).
- README statements vs packet: paper text on 16 participants is quoted and labelled (OK); counts wrong per P0-1.

## Not covered
- SNIRF opened with h5py only for the sibling Hitachi dataset (same reader path); MNE load (coordinator).
- Participant_Information.xlsx not compared with header ages.

## NEEDS_CODE
- dataset_text.py: describe HbT/MISC only when present.
- Gate: a census subject count from the same filename rule is not independent evidence (here both say 5).

## PROPOSED_CONFIG
```json
{
 "reader": "hitachi_csv",
 "allow_failures": true,
 "subject_regex": "(?:^|/)S0*(\\d+)_",
 "run_regex": "_Part(\\d+)_",
 "subjects_expected": 16,
 "subjects_evidence": "16 distinct Sxx codes in the csv file names (12 split into _Part1/_Part2); paper: sixteen healthy adults",
 "task": "motivation",
 "events_note": "Marker codes 1, 2, 3 are the Mark column values of the Hitachi export; see the associated paper (doi:10.1016/j.dib.2024.110260) for their meaning. Per-epoch condition types are in the source files Sxx_type.xlsx.",
 "known_gaps": [
  "The exported Hb data carry the device's 0.1 s moving average (source header).",
  "Simultaneous EEG (EDF), preprocessed and saccade .mat files and the per-subject Sxx_type.xlsx epoch tables are not converted; they stay in the source release."
 ]
}
```
