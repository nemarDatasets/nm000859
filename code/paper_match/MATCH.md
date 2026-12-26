# Paper/report match of this deposit

- Data descriptor: Tustanah Phukhachee (first author) (2024). A simultaneous EEG-fNIRS dataset of the visual cognitive motivation study in healthy adults. Data in Brief. https://doi.org/10.1016/j.dib.2024.110260
- This comparison records the metadata before the equipment fields were updated.
- Article excerpts are from Phukhachee et al. (2024), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The dataset is CC BY 4.0.

| fact | deposit value | paper value | verdict | quote | source/page |
| --- | --- | --- | --- | --- | --- |
| device.make | Hitachi | Hitachi | agree | "The fNIRS data were measured by Hitachi ETG-7100 with a 10 Hz sampling frequency." | doi:10.1016/j.dib.2024.110260, page 2, paragraph 1 |
| device.model | not stated | ETG-7100 | fill | "The fNIRS data were measured by Hitachi ETG-7100 with a 10 Hz sampling frequency." | doi:10.1016/j.dib.2024.110260, page 2, paragraph 1 |
| device.sampling_rate_hz | 10 | 10 | agree | "The fNIRS data were measured by Hitachi ETG-7100 with a 10 Hz sampling frequency." | doi:10.1016/j.dib.2024.110260, page 2, paragraph 1 |
| placement.system | Other (n/a) | 10-20 | fill (note: fNIRS channels and EEG electrodes at 32 shared 10/20 locations) | "EEG-fNIRS data were simultaneously measured at 32 shared locations based on the international 10/20 system" | doi:10.1016/j.dib.2024.110260, page 2, paragraph 1 |
| placement.holder | not stated | two probe sets | fill | "Because there are two probe sets" | doi:10.1016/j.dib.2024.110260, page 4, paragraph 3 |
| participants.n | 16 | 16 | agree | "This dataset comprised EEG and fNIRS data from sixteen healthy adults (age: 21- 37 years; 14 males and 2 females)" | doi:10.1016/j.dib.2024.110260, page 1, paragraph 0 |
| participants.age_range | 21, 37 | 21, 37 | agree | "The participants were 14 male and 2 female adults, aged between 21 and 37." | doi:10.1016/j.dib.2024.110260, page 5, paragraph 4 |
| participants.age_unit | year | years | agree | "Limitations The data in this dataset were acquired from the Asian population, whose ages ranged from 21 to 37 years old." | doi:10.1016/j.dib.2024.110260, page 7, paragraph 6 |
| participants.population | not stated | adults | fill | "This dataset comprised EEG and fNIRS data from sixteen healthy adults" | doi:10.1016/j.dib.2024.110260, page 1, paragraph 0 |
| eeg.make | n/a | Nihon Kohden | fill (note: Modality-specific documentary paper evidence; no EEG data/header overwrite proposed. See the root README.) | "Nihon Kohden Neurofax EEG-1 100 was used for EEG recording within a sampling frequency of 500 Hz." | doi:10.1016/j.dib.2024.110260, page 2, paragraph 1 |
| eeg.model | not stated | Neurofax EEG-1100 | fill (note: Modality-specific documentary paper evidence; no EEG data/header overwrite proposed. See the root README.) | "Nihon Kohden Neurofax EEG-1 100 was used for EEG recording within a sampling frequency of 500 Hz." | doi:10.1016/j.dib.2024.110260, page 2, paragraph 1 |
| eeg.n_channels | 31 | 32 | disagree (note: Exact integer count, not rate tolerance:paper32electrodes vs31storedsignals. No missing signal fabricated;onechannel inonefile250Hz while allothers500Hz.) | "with 32 electrodes was used to measure EEG data" | doi:10.1016/j.dib.2024.110260, page 6, paragraph 5 |
| eeg.sampling_rate_hz | 500 | 500 | agree (note: Modality-specific documentary paper evidence; no EEG data/header overwrite proposed. See the root README.) | "Nihon Kohden Neurofax EEG-1 100 was used for EEG recording within a sampling frequency of 500 Hz." | doi:10.1016/j.dib.2024.110260, page 2, paragraph 1 |
| ethics (committee; protocol) | n/a | Experimental Ethics Committee of the Faculty of Information Science and Electrical Engineering, Kyushu University; ISEE H26-3 | stated | "All experimental procedures were approved by the Experimental Ethics Committee of the Faculty of Information Science and Electrical Engineering, Kyushu University." | doi:10.1016/j.dib.2024.110260, page 5, paragraph 4 |
| ethics (consent) | n/a | signed written informed consent | stated | "volunteered, read, and signed written informed consent" | doi:10.1016/j.dib.2024.110260, page 5, paragraph 4 |
