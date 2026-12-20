# Review packet: mendeley_z92nw4n73t

- cid: mendeley:z92nw4n73t | family: table | census format: generic:csv | device: unknown | licence: CC-BY-4.0 | census hours 14.95 | census participants 5
- BIDS tree: <WORK_DIR>
- converter snapshot: <WORK_DIR> (commit 518b640682)
- dataset config: <WORK_DIR>

## Gate report
```json
{
 "id": "mendeley_z92nw4n73t",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 705,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 560,
   "warning:JSON_KEY_RECOMMENDED": 145
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 28,
  "ok": 28,
  "data_exact": 28,
  "n_times_ok": 28,
  "time_equal": 28,
  "mne_ok": 28
 },
 "events": {
  "expected": 11978,
  "tsv": 11978,
  "src_stim_rows": 11978,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0,
  "onsets_beyond_recording": 0,
  "onset_unparsable": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 151,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 151,
 "bytes": 410270748,
 "subjects": 16,
 "hours": 14.355,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 112, 'duplicates_by_fingerprint': 0}; selected 28; ok 28; fail 0; subjects 16 (census measured 5); hours 14.355; subject rules {'regex': 24, 'auto:census': 4}
- errors: 0
- first and last recordings (of 28):
  - {"bids": "sub-01/nirs/sub-01_task-motivation_run-1_nirs.snirf", "n_times_src": 16161, "n_times_out": 16161, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 375, "events_tsv": 375, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1616.1, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "hemoglobin values are in mM.mm (concentration x path length) as released (from the documented export convention of the software, not the dataset (https://github.com/hkwgc/open-potato (commit 06f4c58b9df9b30f58093c920136c62c880b572d) op/viewer/plot_view1.m:37; op/BlockFilter/FilterDef_MotionCheck.m:6 ; Sut)); SNIRF dataUnit left out becau
  - {"bids": "sub-01/nirs/sub-01_task-motivation_run-2_nirs.snirf", "n_times_src": 16159, "n_times_out": 16159, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 375, "events_tsv": 375, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1615.9, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "hemoglobin values are in mM.mm (concentration x path length) as released (from the documented export convention of the software, not the dataset (https://github.com/hkwgc/open-potato (commit 06f4c58b9df9b30f58093c920136c62c880b572d) op/viewer/plot_view1.m:37; op/BlockFilter/FilterDef_MotionCheck.m:6 ; Sut)); SNIRF dataUnit left out becau
  - {"bids": "sub-02/nirs/sub-02_task-motivation_nirs.snirf", "n_times_src": 32222, "n_times_out": 32222, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 749, "events_tsv": 749, "events_from": "reader_stim", "fs": 10.0, "duration_s": 3222.2, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "hemoglobin values are in mM.mm (concentration x path length) as released (from the documented export convention of the software, not the dataset (https://github.com/hkwgc/open-potato (commit 06f4c58b9df9b30f58093c920136c62c880b572d) op/viewer/plot_view1.m:37; op/BlockFilter/FilterDef_MotionCheck.m:6 ; Sut)); SNIRF dataUnit left out because SNI
  - {"bids": "sub-16/nirs/sub-16_task-motivation_run-1_nirs.snirf", "n_times_src": 16160, "n_times_out": 16160, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 374, "events_tsv": 374, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1616.0, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "hemoglobin values are in mM.mm (concentration x path length) as released (from the documented export convention of the software, not the dataset (https://github.com/hkwgc/open-potato (commit 06f4c58b9df9b30f58093c920136c62c880b572d) op/viewer/plot_view1.m:37; op/BlockFilter/FilterDef_MotionCheck.m:6 ; Sut)); SNIRF dataUnit left out becau
  - {"bids": "sub-16/nirs/sub-16_task-motivation_run-2_nirs.snirf", "n_times_src": 16164, "n_times_out": 16164, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 374, "events_tsv": 374, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1616.4, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "hemoglobin values are in mM.mm (concentration x path length) as released (from the documented export convention of the software, not the dataset (https://github.com/hkwgc/open-potato (commit 06f4c58b9df9b30f58093c920136c62c880b572d) op/viewer/plot_view1.m:37; op/BlockFilter/FilterDef_MotionCheck.m:6 ; Sut)); SNIRF dataUnit left out becau
- aggregates over recordings: {'data_exact': 28, 'time_equal': 28, 'mne_ok': 28, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 28, 'events_from_reader_stim': 28}

## Tree (top level + first subject; tree total 151 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- sub-14
- sub-15
- sub-16
- task-motivation_events.json
- sub-01/nirs/sub-01_task-motivation_run-2_nirs.json
- sub-01/nirs/sub-01_task-motivation_run-1_events.tsv
- sub-01/nirs/sub-01_task-motivation_run-2_events.tsv

## dataset_description.json
```
{
  "Name": "Simultaneous EEG-fNIRS during a visual cognitive motivation task in healthy adults (Phukhachee et al. 2024)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Kaewkamnerdpong, Boonserm",
    "Iramina, Keiji",
    "Angsuwatanakul, Thanate",
    "Phukhachee, Tustanah"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.17632/z92nw4n73t",
    "https://data.mendeley.com/datasets/z92nw4n73t",
    "https://doi.org/10.1016/j.dib.2024.110260"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "518b640682",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.17632/z92nw4n73t",
      "URL": "https://data.mendeley.com/datasets/z92nw4n73t"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.1016/j.dib.2024.110260)."
}

```
## participants.tsv
```
participant_id	age	sex
sub-01	21	M
sub-02	22	M
sub-03	26	M
sub-04	24	F
sub-05	26	M
sub-06	24	M
sub-07	29	M
sub-08	28	M
sub-09	25	M
sub-10	25	F
sub-11	24	M
sub-12	29	M
sub-13	25	M
sub-14	25	M
sub-15	33	M
sub-16	37	M

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "age": {
    "Description": "Age as given in the source (participants.tsv, or the recording file header)",
    "Units": "year"
  },
  "sex": {
    "Description": "Sex as given in the source"
  }
}

```
## README
```
# A simultaneous EEG-fNIRS dataset of the visual cognitive motivation study in healthy adults

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

Motivation has various positive influences on human activity and has been the topic of interest in the educational psychology field. To gain an in-depth understanding and insights into motivation, we must learn from the related brain activity during motivation events. Brain activity signals can be [...]

## Source

- Repository: mendeley (mendeley:z92nw4n73t)
- Dataset DOI: https://doi.org/10.17632/z92nw4n73t
- URL: https://data.mendeley.com/datasets/z92nw4n73t
- Creators (repository metadata): Kaewkamnerdpong, Boonserm; Iramina, Keiji; Angsuwatanakul, Thanate; Phukhachee, Tustanah
- Publication year: 2024
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1016/j.dib.2024.110260 (A simultaneous EEG-fNIRS dataset of the visual cognitive motivation study in healthy adults) [paper link (confirmed, repo;reverse;title)]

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
- 28 of 28 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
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
- Hemoglobin values are in mM.mm (concentration change x optical path length), as released. SNIRF has no dataUnit for this, so the SNIRF files carry none and mne.io.read_raw_snirf reads the values unscaled; channels.tsv states mM.mm. To get a concentration change, divide by the path length (source-detector distance x DPF): Hitachi ETG Hb exports carry no unit line; the vendor convention (
```
## sample sub-01/nirs/sub-01_task-motivation_run-1_nirs.json
```
{
  "TaskName": "motivation",
  "SamplingFrequency": 10.0,
  "NIRSChannelCount": 96,
  "NIRSSourceOptodeCount": 48,
  "NIRSDetectorOptodeCount": 48,
  "RecordingDuration": 1616.1,
  "RecordingType": "continuous",
  "Manufacturer": "Hitachi",
  "FactsProvenance": {
    "wavelengths": {
      "Value": [
        695,
        830
      ],
      "Confidence": "stated",
      "Source": "a release file (.csv) header (\"Measure Information\" block) (config wavelengths_evidence)",
      "Quote": "Wave[nm],695,830"
    },
    "hb_unit": {
      "Value": "mM*mm",
      "Confidence": "software-convention",
      "Source": "https://github.com/hkwgc/open-potato (commit 06f4c58b9df9b30f58093c920136c62c880b572d) op/viewer/plot_view1.m:37; op/BlockFilter/FilterDef_MotionCheck.m:6 ; Sutoko et al. 2018 Neurophotonics 5(4):045001, doi:10.1117/1.NPh.5.4.045001, PMC6181242 (Hitachi R&D authors; Europe PMC fullTextXML)",
      "Quote": "plttyp{2}='dCHb [mM mm]';  |  \"...they set a flag when a difference of amplitude between two consecutive samples was higher than 0.1 mmol mm.\" || the detected optical density data were converted into the product of hemoglobin concentration change and optical path length, which we define as ΔCO2H",
      "Note": "Hitachi ETG Hb exports carry no unit line; the vendor convention (Hitachi POTATo platform + Hitachi-author papers) is mM*mm (concentration change x unknown optical path length). Magnitude is consistent (median |x| ~0.05-0.3) but cannot by itself separate m
```
## sample sub-01/nirs/sub-01_task-motivation_run-1_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 hbo	NIRSCWHBO	S1	D1	n/a	mM.mm	good
S1_D1 hbr	NIRSCWHBR	S1	D1	n/a	mM.mm	good
S2_D2 hbo	NIRSCWHBO	S2	D2	n/a	mM.mm	good
S2_D2 hbr	NIRSCWHBR	S2	D2	n/a	mM.mm	good
S3_D3 hbo	NIRSCWHBO	S3	D3	n/a	mM.mm	good
S3_D3 hbr	NIRSCWHBR	S3	D3	n/a	mM.mm	good
S4_D4 hbo	NIRSCWHBO	S4	D4	n/a	mM.mm	good
S4_D4 hbr	NIRSCWHBR	S4	D4	n/a	mM.mm	good
S5_D5 hbo	NIRSCWHBO	S5	D5	n/a	mM.mm	good
S5_D5 hbr	NIRSCWHBR	S5	D5	n/a	mM.mm	good
S6_D6 hbo	NIRSCWHBO	S6	D6	n/a	mM.mm	good
S6_D6 hbr	NIRSCWHBR	S6	D6	n/a	mM.mm	good
S7_D7 hbo	NIRSCWHBO	S7	D7	n/a	mM.mm	good
S7_D7 hbr	NIRSCWHBR	S7	D7	n/a	mM.mm	good
S8_D8 hbo	NIRSCWHBO	S8	D8	n/a	mM.mm	good
S8_D8 hbr	NIRSCWHBR	S8	D8	n/a	mM.mm	good
S9_D9 hbo	NIRSCWHBO	S9	D9	n/a	mM.mm	good
S9_D9 hbr	NIRSCWHBR	S9	D9	n/a	mM.mm	good
S10_D10 hbo	NIRSCWHBO	S10	D10	n/a	mM.mm	good
S10_D10 hbr	NIRSCWHBR	S10	D10	n/a	mM.mm	good
S11_D11 hbo	NIRSCWHBO	S11	D11	n/a	mM.mm	good
S11_D11 hbr	NIRSCWHBR	S11	D11	n/a	mM.mm	good
S12_D12 hbo	NIRSCWHBO	S12	D12	n/a	mM.mm	good
S12_D12 hbr	NIRSCWHBR	S12	D12	n/a	mM.mm	good
S13_D13 hbo	NIRSCWHBO	S13	D13	n/a	mM.mm	good
S13_D13 hbr	NIRSCWHBR	S13	D13	n/a	mM.mm	good
S14_D14 hbo	NIRSCWHBO	S14	D14	n/a	mM.mm	good
S14_D14 hbr	NIRSCWHBR	S14	D14	n/a	mM.mm	good
S15_D15 hbo	NIRSCWHBO	S15	D15	n/a	mM.mm	good
S15_D15 hbr	NIRSCWHBR	S15	D15	n/a	mM.mm	good
S16_D16 hbo	NIRSCWHBO	S16	D16	n/a	mM.mm	good
S16_D16 hbr	NIRSCWHBR	S16	D16	n/a	mM.mm	good
S17_D17 hbo	NIRSCWHBO	S17	D17	n/a	mM.mm	good
S17_D17 hbr	NIRSCWHBR	S17	D17
```
## sample sub-01/nirs/sub-01_task-motivation_run-1_events.tsv
```
onset	duration	trial_type	value
24.5	n/a	1	1.0
27.5	n/a	2	1.0
28.4	n/a	3	1.0
37.7	n/a	1	1.0
40.7	n/a	2	1.0
42.6	n/a	3	1.0
50.3	n/a	1	1.0
53.3	n/a	2	1.0
54.2	n/a	3	1.0
62.9	n/a	1	1.0
65.9	n/a	2	1.0
67.0	n/a	3	1.0
75.6	n/a	1	1.0
78.6	n/a	2	1.0
80.9	n/a	3	1.0
88.2	n/a	1	1.0
91.2	n/a	2	1.0
93.2	n/a	3	1.0
100.9	n/a	1	1.0
103.9	n/a	2	1.0
105.3	n/a	3	1.0
113.5	n/a	1	1.0
116.5	n/a	2	1.0
118.3	n/a	3	1.0
126.1	n/a	1	1.0
129.1	n/a	2	1.0
131.1	n/a	3	1.0
138.8	n/a	1	1.0
141.8	n/a	2	1.0
144.3	n/a	3	1.0
151.5	n/a	1	1.0
154.5	n/a	2	1.0
156.2	n/a	3	1.0
164.2	n/a	1	1.0
167.2	n/a	2	1.0
170.1	n/a	3	1.0
177.4	n/a	1	1.0
180.4	n/a	2	1.0
182.9	n/a	3	1.0
190.2	n/a	1	1.0
193.2	n/a	2	1.0
195.9	n/a	3	1.0
202.8	n/a	1	1.0
205.8	n/a	2	1.0
207.6	n/a	3	1.0
215.4	n/a	1	1.0
218.4	n/a	2	1.0
221.3	n/a	3	1.0
228.0	n/a	1	1.0
231.0	n/a	2	1.0
233.5	n/a	3	1.0
240.6	n/a	1	1.0
243.6	n/a	2	1.0
246.3	n/a	3	1.0
253.3	n/a	1	1.0
256.3	n/a	2	1.0
257.9	n/a	3	1.0
266.2	n/a	1	1.0
269.2	n/a	2	1.0
272.1	n/a	3	1.0
278.8	n/a	1	1.0
281.8	n/a	2	1.0
284.1	n/a	3	1.0
291.5	n/a	1	1.0
294.5	n/a	2	1.0
297.3	n/a	3	1.0
304.2	n/a	1	1.0
307.2	n/a	2	1.0
310.3	n/a	3	1.0
316.9	n/a	1	1.0
319.9	n/a	2	1.0
321.2	n/a	3	1.0
329.6	n/a	1	1.0
332.6	n/a	2	1.0
334.1	n/a	3	1.0
342.3	n/a	1	1.0
345.3	n/a	2	1.0
347.8	n/a	3	1.0
355.1	n/a	1	1.0
358.1	n/a	2	1.0
359.2	n/a	3	1.0
367.7	n/a	1	1.0
370.7	n/a	2	1.0
372.6	n/a	3	1.0
381.2	n/a	1	1.0
384.2	n/a	2	1.0
386.7	n/a	3	1.0
393.9	n/a	1	1.0
396.9	n/a	2	1.0
399.9	n/a	3	1.0
406.6	n/a	1	1.0
409.6	n/a	2	1.0
413.6	n/a	3	1.
```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
S9	source	n/a	n/a	n/a	n/a	n/a	n/a
S10	source	n/a	n/a	n/a	n/a	n/a	n/a
S11	source	n/a	n/a	n/a	n/a	n/a	n/a
S12	source	n/a	n/a	n/a	n/a	n/a	n/a
S13	source	n/a	n/a	n/a	n/a	n/a	n/a
S14	source	n/a	n/a	n/a	n/a	n/a	n/a
S15	source	n/a	n/a	n/a	n/a	n/a	n/a
S16	source	n/a	n/a	n/a	n/a	n/a	n/a
S17	source	n/a	n/a	n/a	n/a	n/a	n/a
S18	source	n/a	n/a	n/a	n/a	n/a	n/a
S19	source	n/a	n/a	n/a	n/a	n/a	n/a
S20	source	n/a	n/a	n/a	n/a	n/a	n/a
S21	source	n/a	n/a	n/a	n/a	n/a	n/a
S22	source	n/a	n/a	n/a	n/a	n/a	n/a
S23	source	n/a	n/a	n/a	n/a	n/a	n/a
S24	source	n/a	n/a	n/a	n/a	n/a	n/a
S25	source	n/a	n/a	n/a	n/a	n/a	n/a
S26	source	n/a	n/a	n/a	n/a	n/a	n/a
S27	source	n/a	n/a	n/a	n/a	n/a	n/a
S28	source	n/a	n/a	n/a	n/a	n/a	n/a
S29	source	n/a	n/a	n/a	n/a	n/a	n/a
S30	source	n/a	n/a	n/a	n/a	n/a	n/a
S31	source	n/a	n/a	n/a	n/a	n/a	n/a
S32	source	n/a	n/a	n/a	n/a	n/a	n/a
S33	source	n/a	n/a	n/a	n/a	n/a	n/a
S34	source	n/a	n/a	n/a	n/a	n/a	n/a
S35	source	n/a	n/a	n/a	n/a	n/a	n/a
S36	source	n/a	n/a	n/a	n/a	n/a	n/a
S37	source	n/a	n/a	n/a	n/a	n/a	n/a
S38	source	n/a	n/a	n/a	n/a	n/a	n/a
S39	source	n/a	n/a	n/a	n/a	n/a	n/a
S40	source	n/a	n/a	n/a	n/a	n/a	n/a
S41	source	n/a	n/a	n/a	n/a	n/a	n/a
S42	source	n/a	n/a	n/a	n/
```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
