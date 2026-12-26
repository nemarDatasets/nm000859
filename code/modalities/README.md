# EEG conversion and timing checks

The historical EEG converter in `scripts/fnirs_modal/` requires the original release, external participant mapping and pipeline configuration. Those inputs are outside this dataset.

In `eeg_report.json`, each item identifies a BIDS run by subject, task and optional run number. The report omits input and output filenames. The reduced-rate channel list groups exceptions by recording without file identifiers.

The timing check pairs EEG and fNIRS markers after estimating one offset per run. In `sync`, `n_a` counts EEG annotations and `n_b` counts fNIRS events. Add `offset_s` to an EEG onset to estimate the corresponding fNIRS time in seconds. The separate linear fit uses `fit_offset_s` and a slope of 1 + `drift_ppm` / 1,000,000. Neither adjustment has been applied to the event tables.
