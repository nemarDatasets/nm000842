# Review packet: zenodo_21638584

- cid: zenodo:21638584 | family: table | census format: generic:tsv | device: Artinis | licence: CC-BY-4.0 | census hours 39.67 | census participants unknown
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/zenodo_21638584/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/7914b86bfb/scripts/fnirs_bids (commit 7914b86bfb)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/7914b86bfb/scripts/fnirs_bids/configs/zenodo_21638584.json

## Gate report
```json
{
 "id": "zenodo_21638584",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 32,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 20,
   "warning:JSON_KEY_RECOMMENDED": 10,
   "warning:TOO_FEW_AUTHORS": 1,
   "warning:EVENTS_TSV_MISSING": 1
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 1,
  "ok": 1,
  "data_exact": 1,
  "n_times_ok": 1,
  "time_equal": 1,
  "mne_ok": 0
 },
 "events": {
  "expected": 0,
  "tsv": 0,
  "src_stim_rows": 0,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 10,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 10,
 "bytes": 42941541,
 "subjects": 1,
 "hours": 0.203,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 1, 'duplicates_by_fingerprint': 0}; selected 1; ok 1; fail 0; subjects 1 (census measured unknown); hours 0.203; subject rules {'auto:folder': 1}
- errors: 0
- first and last recordings (of 1):
  - {"bids": "sub-p001/nirs/sub-p001_task-standstill_nirs.snirf", "n_times_src": 54931, "n_times_out": 54931, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 75.0, "duration_s": 732.413, "pos_dim": 0, "mne_ok": false, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 75.0 Hz (README \u00a71/\u00a72 'O2Hb/HHb at 75 Hz'; fnirs_data/channel_legend.txt 'Datafile sample rate: 75.00 Hz'; metadata/fnirs_data_dictionary.tsv '54931 rows @ 75 Hz'; probe timestamps give 74.95 Hz over 732.9 s)"], "types": {"NIRSCWHBO": 48, "NIRSCWHBR": 48}}
- aggregates over recordings: {'data_exact': 1, 'time_equal': 1, 'mne_ok': 0, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 1, 'events_from_reader_stim': 1}

## Tree (top level + first subject; tree total 10 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-p001
- sub-p001/nirs/sub-p001_task-standstill_channels.tsv
- sub-p001/nirs/sub-p001_coordsystem.json
- sub-p001/nirs/sub-p001_optodes.tsv
- sub-p001/nirs/sub-p001_task-standstill_nirs.json
- sub-p001/nirs/sub-p001_task-standstill_nirs.snirf

## dataset_description.json
```
{
  "Name": "fNIRS standstill: frontal near-infrared spectroscopy with synchronous head IMU (single recording)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Jensenius, Alexander Refsum"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.5281/zenodo.21964830",
    "https://zenodo.org/doi/10.5281/zenodo.21638584"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "7914b86bfb",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.5281/zenodo.21964830",
      "URL": "https://zenodo.org/doi/10.5281/zenodo.21638584"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release (see SourceDatasets)."
}

```
## participants.tsv
```
participant_id
sub-p001

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# fNIRS standstill: frontal near-infrared spectroscopy with synchronous head IMU (single recording)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

A single 12-minute standstill recording (2023-12) with an Artinis Brite frontal fNIRS headband (24 O2Hb/HHb channels, 75 Hz) and its built-in 6-axis IMU logged on the same clock. The full time-series is provided as an open spreadsheet export (with the channel legend); the proprietary OxySoft raw [...]

## Source

- Repository: zenodo (zenodo:21638584)
- Dataset DOI: https://doi.org/10.5281/zenodo.21964830
- URL: https://zenodo.org/doi/10.5281/zenodo.21638584
- Creators (repository metadata): Jensenius, Alexander Refsum
- Publication year: 2026
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)

## Contents of this copy

- Recordings converted: 1 of 1 selected (table files in the release); subjects: 1; total duration: 0.203 h.
- fNIRS recording files found by the census, by format: {'table': 1}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'png': 9, 'wav': 3, 'mp4': 2, 'cff': 2, 'py': 1}. They stay available from the source repository.
- Head IMU (ACC/GYR of both probes), probe timestamps and battery columns, the synchronised session streams (session_data/: phone, watch, audio, video features) and the audio/video media (session_av/, including face video) are not included; they remain available from the source.
- Tasks (BIDS task labels): standstill.
- Device (census): Artinis.
- Signal type (census): Hb concentration (table names/headers).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWHBO': 48, 'NIRSCWHBR': 48}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 1 converted subjects. No per-subject demographic table was found in the release, so only participant_id is given.

## Conversion

- signal tables were written to SNIRF 1.1. Hemoglobin columns became processed channels (SNIRF dataType 99999 with dataTypeLabel HbO/HbR/HbT; BIDS types NIRSCWHBO/NIRSCWHBR, HbT as MISC); values are unchanged. The tables carry no probe layout, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions exist (optodes n/a). Event codes from the marker column became stim groups; durations are n/a.
- OxySoft export of one Artinis Brite (two probes) standstill recording: sample_index, 96 alternating <probe>_Rx<r>_-_Tx<t>_O2Hb/_HHb concentration columns (48 channels), then head IMU, timestamp, battery and an empty Event column (not converted).
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 0 of 1 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: signal table without a probe layout: source/detector indices are the table channel numbers; time = sample index / 75.0 Hz (README §1/§2 'O2Hb/HHb at 75 Hz'; fnirs_data/channel_legend.txt 'Datafile sample rate: 75.00 Hz'; metadata/fnirs_data_dictionary.tsv '54931 rows @ 75 Hz'; probe timestamps give 74.95 Hz over 732.9 s).

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (d) montage / 10-10 names only.

## Events

- 0 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- The fNIRS files of this release carry no event markers.

## Known gaps

- no associated paper identified.
- concentration unit not stated in the column dictionary (unit field empty) -> n/a.
- Rx/Tx labels repeat across the two probes (25054, 25055), so source/detector indices are the table channel numbers 1-48 in column order (probe 25054 first), not the Rx/Tx numbers.
- census counts 55009 rows while metadata/fnirs_data_dictionary.tsv states 54931 samples; time is sample index / 75 Hz.
- Event column empty (dictionary: no OxySoft events recorded); IMU, timestamp and battery columns are not converted.
- no associated paper: the source README states that the paper once cited is not being written; doi:10.13039/501100005416 in the repository metadata is a funder ID.
- column names read from the file header and metadata/fnirs_data_columns_dictionary.tsv (the inspection sampled only session_data/ tables).


```
## sample sub-p001/nirs/sub-p001_task-standstill_nirs.json
```
{
  "TaskName": "standstill",
  "SamplingFrequency": 75.0,
  "NIRSChannelCount": 96,
  "NIRSSourceOptodeCount": 48,
  "NIRSDetectorOptodeCount": 48,
  "RecordingDuration": 732.413,
  "RecordingType": "continuous"
}

```
## sample sub-p001/nirs/sub-p001_task-standstill_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 hbo	NIRSCWHBO	S1	D1	n/a	n/a	good
S1_D1 hbr	NIRSCWHBR	S1	D1	n/a	n/a	good
S2_D2 hbo	NIRSCWHBO	S2	D2	n/a	n/a	good
S2_D2 hbr	NIRSCWHBR	S2	D2	n/a	n/a	good
S3_D3 hbo	NIRSCWHBO	S3	D3	n/a	n/a	good
S3_D3 hbr	NIRSCWHBR	S3	D3	n/a	n/a	good
S4_D4 hbo	NIRSCWHBO	S4	D4	n/a	n/a	good
S4_D4 hbr	NIRSCWHBR	S4	D4	n/a	n/a	good
S5_D5 hbo	NIRSCWHBO	S5	D5	n/a	n/a	good
S5_D5 hbr	NIRSCWHBR	S5	D5	n/a	n/a	good
S6_D6 hbo	NIRSCWHBO	S6	D6	n/a	n/a	good
S6_D6 hbr	NIRSCWHBR	S6	D6	n/a	n/a	good
S7_D7 hbo	NIRSCWHBO	S7	D7	n/a	n/a	good
S7_D7 hbr	NIRSCWHBR	S7	D7	n/a	n/a	good
S8_D8 hbo	NIRSCWHBO	S8	D8	n/a	n/a	good
S8_D8 hbr	NIRSCWHBR	S8	D8	n/a	n/a	good
S9_D9 hbo	NIRSCWHBO	S9	D9	n/a	n/a	good
S9_D9 hbr	NIRSCWHBR	S9	D9	n/a	n/a	good
S10_D10 hbo	NIRSCWHBO	S10	D10	n/a	n/a	good
S10_D10 hbr	NIRSCWHBR	S10	D10	n/a	n/a	good
S11_D11 hbo	NIRSCWHBO	S11	D11	n/a	n/a	good
S11_D11 hbr	NIRSCWHBR	S11	D11	n/a	n/a	good
S12_D12 hbo	NIRSCWHBO	S12	D12	n/a	n/a	good
S12_D12 hbr	NIRSCWHBR	S12	D12	n/a	n/a	good
S13_D13 hbo	NIRSCWHBO	S13	D13	n/a	n/a	good
S13_D13 hbr	NIRSCWHBR	S13	D13	n/a	n/a	good
S14_D14 hbo	NIRSCWHBO	S14	D14	n/a	n/a	good
S14_D14 hbr	NIRSCWHBR	S14	D14	n/a	n/a	good
S15_D15 hbo	NIRSCWHBO	S15	D15	n/a	n/a	good
S15_D15 hbr	NIRSCWHBR	S15	D15	n/a	n/a	good
S16_D16 hbo	NIRSCWHBO	S16	D16	n/a	n/a	good
S16_D16 hbr	NIRSCWHBR	S16	D16	n/a	n/a	good
S17_D17 hbo	NIRSCWHBO	S17	D17	n/a	n/a	good
S17_D17 hbr	NIRSCWHBR	S17	D17	n/a	n/a	good
S18_D18 hbo	NIRSCWHBO	S18	D18	n/a	n/a	good
S18_D18 h
```
## sample sub-p001/nirs/sub-p001_task-standstill_events.tsv
```

```
## sample sub-p001/nirs/sub-p001_optodes.tsv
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
## sample sub-p001/nirs/sub-p001_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
