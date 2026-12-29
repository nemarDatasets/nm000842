[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000842-blue)](https://doi.org/10.82901/nemar.nm000842)

# fNIRS standstill: frontal near-infrared spectroscopy with synchronous head IMU (single recording)

This BIDS derivative contains frontal fNIRS and two motion streams from one person standing still. The task label `standstill` refers to that single trial. The fNIRS values are haemoglobin concentration changes exported by OxySoft.

## Source

Alexander Refsum Jensenius, [fNIRS standstill: frontal near-infrared spectroscopy with synchronous head IMU (single recording)](https://doi.org/10.5281/zenodo.21964830), Zenodo release 1.5.1, DOI `10.5281/zenodo.21964830`. The data are licensed under CC-BY-4.0. Please cite the release and this conversion.

## Recordings

There is 1 participant, 0 sessions encoded as BIDS session directories and 3 recordings in total. The participant table contains only the BIDS label. There are no event tables. The source event column was empty.

| Stream | Channels | Samples or rows | Rate | Duration |
| --- | ---: | ---: | --- | --- |
| Artinis Brite fNIRS (1 SNIRF recording) | 96 | 54,931 | 75 Hz | 732.413 s |
| Head motion (`tracksys-brite`, TSV) | 12 | 54,931 | 75 Hz | 732.413 s |
| Chest motion (`tracksys-phone`, TSV) | 18 | 85,121 | 140.811 Hz effective row rate | 604.540 s |

The Brite probes share a clock with the fNIRS signal. Each contributes three accelerometer and three gyroscope axes. The Samsung Galaxy S23 log interleaves measurements from different sensors. Its accelerometer runs at about 51 Hz and its gyroscope at about 15 Hz.

The first and last phone timestamps are 0.039683 and 604.539615 seconds after logger start. The table gives the elapsed time from logger start. The 604.505 seconds in `code/modalities/motion_report.json` is the row count divided by the rounded mean row rate. Use the time column for individual samples. The source README estimates that phone time zero falls 134 seconds into the fNIRS recording.

## Conversion scope and privacy

Two tables from the source archive supply all three recordings. The standstill time series supplies the optical and head motion data. The raw phone log supplies the chest data. The phone table retains pressure and light readings but omits the logger gain setting. The conversion also excludes probe timestamps, battery values, calibration flags, wrist measurements, audio and video features, diary data, montage images, proprietary project files and audiovisual recordings.

The current tree contains no `sourcedata/` directory or source archive. The four source documents listed in the earlier inventory (`CITATION.cff`, `LICENSE.txt`, `README.md` and `SHA256SUMS.txt`) are no longer bundled. The root README and LICENSE describe this distribution. The SNIRF measurement date and time are marked unknown. Motion timing is relative to the recording clocks.

## Interpreting the fNIRS channels

The source describes a 24-channel montage and lists 96 signal columns in its time-series export. Across the two probes, the conversion preserves 48 HbO and 48 HbR traces at the acquisition rate of 75 Hz. Each exported pair receives one source and one detector index in table order because the device labels repeat across probes. The 48 indices of each kind are logical labels. The source describes 40 physical sources and 16 receivers. Coordinates are unavailable in the signal table.

The `uM` unit follows the OxySoft manual cited in `code/facts.json`. The table itself omits the unit. The conversion did not rescale the values.

The channel check in `code/qc/channels.json` counts adjacent samples with equal values. In 18 of 96 channels, more than half of consecutive sample pairs had equal values. The longest constant stretch across all channels was 40 samples at 75 Hz. All channels remain included. The author cautions that the montage lacks short-separation channels and requires systemic correction before neural inference.

The conversion scripts and review records in `code/` document separate processing stages. The initial fNIRS conversion predates the addition of motion. The report in `derivatives/neuralreport/` covers the single fNIRS recording.

## Ethics

The author describes the self-recording in section 9 of the [source README](https://zenodo.org/records/21964830/files/README.md).

> Single participant = the author, who recorded and is depositing these data.

The only participant is the author, who recorded and published these data. The source names no ethics committee. No committee approval is claimed here, because this is a self-recording by the author.
