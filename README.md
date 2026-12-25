# A simultaneous EEG-fNIRS dataset of the visual cognitive motivation study in healthy adults

The original source files (sourcedata/) are not part of this NEMAR copy: they were removed on 2026-12-25. Statements below about sourcedata/ describe earlier versions.

## Summary

This is a BIDS derivative release of the Mendeley Data record [10.17632/z92nw4n73t](https://doi.org/10.17632/z92nw4n73t), with synchronized fNIRS and EEG recordings for a visual cognitive motivation task. It contains 16 subjects, 0 sessions, and 56 total BIDS recordings: 28 fNIRS SNIRF recordings with 96 channels per recording at 10.0 Hz, plus 28 synchronized EEG EDF recordings with 31 channels per recording at 500.0 Hz.

The dataset is licensed CC-BY-4.0. Please cite the original data release and the associated data descriptor: Phukhachee et al. (2024), [A simultaneous EEG-fNIRS dataset of the visual cognitive motivation study in healthy adults](https://doi.org/10.1016/j.dib.2024.110260).

## Contents

- `sub-01/` through `sub-16/`: subject directories. Each has `eeg/` and `nirs/` data, sidecars, channel tables, and event files. There are no session directories.
- `participants.tsv` and `participants.json`: metadata for all 16 subjects.
- `task-motivation_events.json`: task event metadata.
- `derivatives/neuralreport/`: NeuralReport QC summary (`README.md`, `dataset_description.json`, `report.html`, and `summary.json`).
- `sourcedata/mendeley_z92nw4n73t/`: selected source provenance, manifests, and exclusion records.
- `sourcedata/paper/10.1016_j.dib.2024.110260.txt`: plain-text metadata/extract reference for the associated paper. No PDF is included.
- `code/`: conversion, modality, processing, QC, paper-match, review, and tracking materials.
- `dataset_description.json`, `CHANGES`, and `LICENSE`: root metadata, change history, and the official CC-BY-4.0 license.

## fNIRS

The 28 fNIRS SNIRF recordings contain oxygenated and deoxygenated haemoglobin concentration changes from a Hitachi ETG-7100 at 10.0 Hz. Each recording has 96 channels. The released values are preserved; optical-density or other preprocessing is not inferred here. `code/processing/README` describes the optional processing pipeline.

## EEG

The 28 EEG EDF recordings are synchronized to the fNIRS recordings, with one EEG recording corresponding to each fNIRS recording. Each has 31 EEG channels at 500.0 Hz. EDF headers were anonymized while signal bytes were preserved. EDF+ annotations are represented in the corresponding `events.tsv` files. Per-recording synchronization details are in `code/modalities/eeg_report.json`.

## Provenance and known limitations

Source provenance and file-selection notes are in `sourcedata/README`, with the source license in `sourcedata/LICENCE-source.txt`. The paper extract license note is in `sourcedata/paper/LICENSE.txt`.

The data descriptor reports 32 EEG electrodes, while the deposited recordings contain 31 signal channels per recording; the deposited data are retained unchanged. Optode positions stored as NaN in the SNIRF probe are documented in the conversion and sidecar metadata.

## Directory layout

```text
dataset_description.json  participants.tsv/json  task-motivation_events.json
README.md  CHANGES  LICENSE  .bidsignore
sub-01/ ... sub-16/        EEG and fNIRS BIDS recording files
derivatives/neuralreport/  NeuralReport QC files
sourcedata/mendeley_z92nw4n73t/  source manifests and provenance
sourcedata/paper/          plain-text paper extract and license note
code/                      conversion, processing, QC, review, and provenance code
```
