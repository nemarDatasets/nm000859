# A simultaneous EEG-fNIRS dataset of the visual cognitive motivation study in healthy adults

[![Paper DOI](https://img.shields.io/badge/Paper%20DOI-10.1016%2Fj.dib.2024.110260-blue)](https://doi.org/10.1016/j.dib.2024.110260)

NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). Please cite the original release.
## Dataset type: derivative
- dataset_description.json says DatasetType "derivative" because the release holds oxygenated haemoglobin (HbO) and deoxygenated haemoglobin (HbR) concentration changes, not measured light intensities. The values are those of the release, unchanged.
- Processing not described by the source: neither the repository record nor the files of the release say how these values were produced from the measured intensities. Source format as read by the converter: Hitachi ETG csv exports.
## Original description (repository metadata, shortened)

Motivation has various positive influences on human activity and has been the topic of interest in the educational psychology field. To gain an in-depth understanding and insights into motivation, we must learn from the related brain activity during motivation events. Brain activity signals can be [...]


## Citation and contact

Kaewkamnerdpong, Boonserm, Iramina, Keiji, Angsuwatanakul, Thanate, Phukhachee, Tustanah. "A simultaneous EEG-fNIRS dataset of the visual cognitive motivation study in healthy adults". https://data.mendeley.com/datasets/z92nw4n73t. This deposit is a converted from upstream recordings BIDS conversion of that release.

## Source

- Repository: mendeley (mendeley:z92nw4n73t)
- Dataset DOI: https://doi.org/10.17632/z92nw4n73t
- URL: https://data.mendeley.com/datasets/z92nw4n73t
- Creators (repository metadata): Kaewkamnerdpong, Boonserm; Iramina, Keiji; Angsuwatanakul, Thanate; Phukhachee, Tustanah
- Publication year: 2024
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1016/j.dib.2024.110260 (A simultaneous EEG-fNIRS dataset of the visual cognitive motivation study in healthy adults) [paper link (confirmed, repo;reverse;title)]


## Licence and ethics status (2026-12-01)

- Licence recorded for this deposit: CC-BY-4.0 (matching the open licence declared by the source repository).
- Ethics approvals recorded in dataset_description.json: All experimental procedures were approved by the Experimental Ethics Committee of the Faculty of Information Science and Electrical Engineering, Kyushu University..


## At a glance

- 16 participant(s); 28 SNIRF recording(s); task(s): motivation; device (sidecar): Hitachi ETG-7100; sampling 10.0 Hz (conversion is converted from upstream recordings; details in Conversion below).

## Contents of this copy

- Recordings converted: 28 of 28 selected (table files in the release); subjects: 16; total duration: 14.355 h.
- fNIRS recording files found by the census, by format: {'table': 112}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'mat': 33, 'edf': 28, 'xlsx': 19, 'ced': 1, 'xls': 1, 'pdf': 1}. They stay available from the source repository.
- Tasks (BIDS task labels): motivation.
- Signal type (census): Hb concentration (table names/headers).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWHBO': 1344, 'NIRSCWHBR': 1344}. channels.tsv units are n/a unless the SNIRF file states a dataUnit or the Data provenance section below gives the unit.

## Participants

- participants.tsv lists the 16 converted subjects. Columns age, sex come from the source participants.tsv or the recording file headers (16 subjects).
- Paper text on participants (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "There were 16 participants recruited with informed consent."
- Paper text on age range (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "This dataset comprised EEG and fNIRS data from sixteen healthy adults (age: 21- 37 years; 14 males and 2 females) during the cognitive motivation task with visu"
- Paper text on sex split (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "This dataset comprised EEG and fNIRS data from sixteen healthy adults (age: 21- 37 years; 14 males and 2 females) during the cognitive motivation task with visu"

## Conversion

- Hitachi ETG csv exports were written to SNIRF 1.1. Hemoglobin columns became processed channels (SNIRF dataType 99999 with dataTypeLabel HbO/HbR; BIDS types NIRSCWHBO/NIRSCWHBR); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a). Event codes from the marker (or Task) column became stim groups.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- Notes from the readers: Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period); hemoglobin values are in mM.mm (concentration x path length) as released (from the documented export convention of the software, not the dataset (https://github.com/hkwgc/open-potato (commit 06f4c58b9df9b30f58093c920136c62c880b572d) op/viewer/plot_view1.m:37; op/BlockFilter/FilterDef_MotionCheck.m:6 ; Sut)); SNIRF dataUnit left out because SNIRF/MNE have no such unit; channels.tsv units states it; probe wavelengths [695.0, 830.0] nm (hemoglobin-only source file) from stated by the data release (a release file (.csv) header ("Measure Information" block) (config wavel).

## Data provenance

Acquisition facts that the recording files do not state, with where each value comes from. Confidence: stated (the release), paper (associated paper), device-spec (manufacturer specification of the named model), software-convention (documented export convention of the software that wrote the files), derived-from-data (a test on the data).

| Fact | Value | Source | Quote | Confidence |
|---|---|---|---|---|
| Wavelengths (nm) | 695, 830 | a release file (.csv) header ("Measure Information" block) (config wa... | Wave[nm],695,830 | stated |
| Hemoglobin unit | mM*mm | https://github.com/hkwgc/open-potato (commit 06f4c58b9df9b30f58093c920136c62c880b572d) op/viewer/plot_view1.m:37; op/BlockFilter/FilterDef_MotionCheck.m:6 ; ... | plttyp{2}='dCHb [mM mm]'; / "...they set a flag when a difference of amplitude between two consecutive samples was higher than 0.1 mmol mm." // the detected optical density data were converted into the product of hemoglobin concentration change and optical path length, which we define as ΔCO2H | software-convention |
| Sampling frequency (Hz) | 10 | PMC10964074 (doi:10.1016/j.dib.2024.110260) | The fNIRS data were measured by Hitachi ETG-7100 with a 10 Hz sampling frequency. | paper |
| Device | Hitachi ETG-7100 | PMC10964074 | the raw data in comma-separated values file format (.csv) from the measurement machine (Hitachi NIRS ETG-7100). | paper |

- Flag: Hemoglobin unit not stated by the release or its paper; the value comes from the device specification, a software convention or a test on the data (see Confidence), not from the dataset.

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 11978 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Marker codes 1, 2, 3 are the Mark column values of the Hitachi export; see the associated paper (doi:10.1016/j.dib.2024.110260) for their meaning. Per-epoch condition types are in the source files Sxx_type.xlsx.

## Known gaps

- The exported Hb data carry the device's 0.1 s moving average (source header)..
- Preprocessed and saccade .mat files and the per-subject Sxx_type.xlsx epoch tables are not converted; they stay in the source release. The simultaneous EEG (EDF) is included (section 'EEG (added to this copy)').

## EEG (added to this copy)

- 28 EEG recordings of 16 subjects were added under sub-*/eeg/: one EDF file per fNIRS run, copied from the release (S<nn>.edf and S<nn>_part<k>.edf; part <k> is run-<k> of the fNIRS files, and subjects recorded in one part have no run label, as in the fNIRS files). Total duration 14.204 h; sampling rate 500.0 Hz.
- The data records are the release's bytes (checked for all 28 files). Only the EDF header was anonymised: patient field 'X X X X', recording field 'Startdate X X X X', start date and time set to the EDF 'unknown' value 01.01.85 00.00.00 (the fNIRS files of this copy carry no measurement date either).
- Channels keep the names of the EDF file (amplifier inputs A1-A30 and A64). The release table Raw_EEG_channel_reference.xls gives their 10-20 positions, which are in channels.tsv 'description'; Location.ced of the release lists the same positions in the same order. All 31 signal channels are EEG. In 1 files, 1 channel(s) are stored at a lower rate than the file rate (channels.tsv sampling_frequency; MNE resamples them when reading).
- Units: microvolts as stated in the EDF headers (MNE reads volts). Median absolute EEG value per recording 12.597-49.219 microvolts; median absolute deviation from the channel median 8.008-23.73 microvolts (first 60 s), as expected for scalp EEG in microvolts.
- Events: the EDF+ annotations of each file ('DC trigger 9', the amplifier's trigger input DC09 in the release table), one events.tsv row per annotation. The release's *_annotations.txt files ('DC9') hold the same onsets for 27 of 28 recordings.
- Sync with the fNIRS runs (EEG annotation onsets against the fNIRS events.tsv onsets of the same run, one constant offset per run, 0.1 s tolerance): 28 shared. Per-run offsets, matched events and clock drift are in code/modalities/eeg_report.json.
- PowerLineFrequency: n/a (the EEG spectrum of the first recordings did not settle it); EEGReference: not stated in the release (n/a).

## Source data, code and quality checks (version 1.0.1)

- sourcedata/mendeley_z92nw4n73t/: provenance and manifest files from the source release (redundant raw EDFs with original acquisition dates, .xlsx/.xls spreadsheets, PDF, and raw CSVs omitted; all 28 BIDS EEG EDFs in sub-*/eeg/ have sanitized headers and original files remain at https://doi.org/10.17632/z92nw4n73t) (see sourcedata/README for origin, retrieval date, checksums, licence and the files left out by the privacy screen).
- code/: the conversion code and inputs used for this copy, run.sh to reproduce it from sourcedata/, review and gate reports.
- code/processing/: one-command fNIRS processing (`python code/processing/fnirs_pipeline.py --config code/processing/config.py`), see code/processing/README.
- code/qc/: unit check FLAG (hbo: declared unit implies median SD 316 uM (outside 0.005-50.0 uM); magnitudes fit uM (scaling factor ~1e+3); declared unit implies median SD 295 uM (outside 0.005-50.0 uM); magnitudes fit uM (scaling factor ~1e+3); hbr: declared unit implies median SD 228 uM (outside 0.005-50.0 uM); magnitudes fit); channel layout CONSISTENT, 4 outlier recordings.

## Paper and verification

- Data descriptor: Tustanah Phukhachee (first author) (2024). A simultaneous EEG-fNIRS dataset of the visual cognitive motivation study in healthy adults. Data in Brief. https://doi.org/10.1016/j.dib.2024.110260
- Association with this dataset: confirmed (data statement: Data in Brief descriptor of the Mendeley Data release with the same title / deposit ReferencesAndLinks doi:10.17632/z92nw4n73t and doi:10.1016/j [...]; N: 16 healthy adults aged 21-37 / deposit Current exact main: 16 subjects; nirs28, eeg28; task: visual cognitive motivation task (want / do-not-want to remember scenes) with recognition test / deposit Current tasks {"motivation": 28}; device: Hitachi ETG-7100, 10 Hz, two probe sets / deposit Current NIRS metadata: {"Manufacturer": {"Hitachi": 28}, "ManufacturersModelName": null, "SamplingFreq [...]; authors: Phukhachee T., Angsuwatanakul T., Iramina K., Kaewkamnerdpong B. (Data in Brief 2024) / deposit same four authors).
- Checked against this deposit at commit b5f9f1120dcc (match in code/paper_match/match.json; every fact with deposit value, paper value, verdict, quote and source/page in code/paper_match/MATCH.md).
- Agrees (6): device.make (Hitachi); device.sampling_rate_hz (10); participants.n (16); participants.age_range (21, 37); participants.age_unit (years); eeg.sampling_rate_hz (500).
- Filled in from the data descriptor (2): ManufacturersModelName = ETG-7100 in *_nirs.json (28 files) (doi:10.1016/j.dib.2024.110260, page 2, paragraph 1); EthicsApprovals = All experimental procedures were approved by the Experimental Ethics Committee of the Faculty of Information Science and [...] in dataset_description.json (doi:10.1016/j.dib.2024.110260, page 5, paragraph 4).
- Stated by the data descriptor, not in the BIDS metadata of this deposit (documented in MATCH.md, not written into data or participant files) (5): placement.system (10-20); placement.holder (two probe sets); participants.population (adults); eeg.make (Nihon Kohden); eeg.model (Neurofax EEG-1100).
- Disagrees (1): eeg.n_channels: deposit 31, data descriptor 32. The data were kept; see Known issues.
- Ethics (data descriptor): "All experimental procedures were approved by the Experimental Ethics Committee of the Faculty of Information Science and Electrical Engineering, Kyushu University." (doi:10.1016/j.dib.2024.110260, page 5, paragraph 4); consent: "volunteered, read, and signed written informed consent".

## Known issues

- Paper/report check, eeg.n_channels: the data descriptor states 32 (doi:10.1016/j.dib.2024.110260, page 6, paragraph 5); the deposited data show 31 (match note: Exact integer count, not rate tolerance:paper32electrodes vs31storedsignals. No missing signal fabricated;onechannel inonefile250Hz while allothers500Hz.). The data were kept as released (raw data are the reference).
## SNIRF container notes
- Optode positions are stored as NaN in the SNIRF probe: the conversion kept only positions stored inside the original recording files, and these carried none (earlier versions of these files held zeros, which are not positions). Positions kept elsewhere in the original release (for example probe or layout files) may still be recovered.
- All 28 files open with `mne.io.read_raw_snirf` (MNE-Python 1.13.2) and pass the pysnirf2 validator; the data arrays are identical to the previous version.


## Directory layout

- `sub-01/` .. `sub-16/` (`16` subjects): BIDS subject directories holding recording files, sidecar JSONs, channels, events, and montage tables.
- `participants.tsv`, `participants.json`: Participant metadata for all `16` subjects.
- `derivatives/neuralreport/`: 4-file NeuralReport QC summary.
- `dataset_description.json`, `CHANGES`, `README.md`: Root BIDS metadata.
