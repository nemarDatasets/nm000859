VERIFY: RESOLVED
P0-1 RESOLVED 16 subject dirs; gate subjects 16 GATE_OK. conversion_report n_times_out: sub-01 run-1/run-2 16161/16159, sub-02 32222 (single file, =S02), sub-05 16146/16202, sub-16 16160/16164.
exclude_hbt: NOT applied to this dataset. The snapshot is c23d9f42a1 (STATE last gated_ok 2026-11-05T08:02:32Z, not re-run at 1705619bfe), and configs/mendeley_z92nw4n73t.json has no exclude_hbt key. This does not matter: the source has no HbT (types NIRSCWHBO 1344 / NIRSCWHBR 1344, no MISC), and MNE opens 28/28. Wrong text for the coordinator (not P1): README line 37 says "dataTypeLabel HbO/HbR/HbT ... HbT as MISC", but there is no HbT (review P3-4; dataset_text.py NEEDS_CODE).
Gate: GATE_OK, privacy 0. Wavelengths 695/830 come from the source header.

--- previous verify ---
VERIFY: RESOLVED
P0-1 RESOLVED config (code/73d18a11e3 configs/mendeley_z92nw4n73t.json) subject_regex `(?:^|/)S0*(\d+)_`, run_regex `_Part(\d+)_`, subjects_expected 16; gate_report subjects 16, GATE_OK; 28 snirf; sub-01 run-1/run-2 16161/16159 samples (S01 Part1/Part2), sub-02 single run 32222 samples (=S02); sub-05 and sub-16 present with run-1/run-2; participants.tsv 16 rows.

Notes: STATE last = gated_ok (2026-11-05T04:09:34Z), snapshot 73d18a11e3. Subject labels are digits 01..16, not name-like. No new P0.
