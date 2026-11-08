"""nm000842 / zenodo_21638584 (fNIRS standstill, single recording, CC-BY-4.0): head IMU of the fNIRS headband and the
chest phone IMU of the same session, as BIDS motion.

Release: fNIRS.zip with fnirs_data/timeseries_standstill_348.tsv (the fNIRS of this copy plus the headband's built-in
6-axis IMU of both probes, columns ACC_<axis>_<probe>_mg and GYR_<axis>_<probe>, on the same rows at 75 Hz) and
session_data/phone_348_raw.tsv (Samsung Galaxy S23 on a chest strap, Physics Toolbox Sensor Suite, interleaved log: each
row is one sensor update, the other columns hold their last value; column 'time' = seconds from the logger start).
Units from metadata/channel_map.tsv (accelerometer milli-g, gyroscope deg/s) and metadata/phone_data_dictionary.tsv
(gF* in g, a* in m/s2, w* rad/s, p hPa, B* uT, Azimuth/Pitch/Roll deg).
Labels: the single fNIRS recording of this copy (source code fnirs_data -> p001, task standstill); session_data/ holds
"the same session's other data types" (release README section 1.1; same session number 348 in all file names).
Sync: head IMU = same rows as the fNIRS samples (same file and clock). Phone: no shared clock; the release README and
session_av/README.md state that phone t = 0 is 134 s into the fNIRS recording, measured by the authors from the signals
(cross-correlation of instantaneous cardiac frequency, r = 0.76, and of band-limited speed envelopes, r = 0.63).
Not added: session_data/watch_348.tsv (heart rate and uncalibrated skin temperature at 1 Hz): its time origin relative
to the fNIRS is not documented (the session log metadata/session_log_348.tsv is the diary row and holds no timing), so a
physio StartTime cannot be stated; audio/video files and their feature tables (never); probe timestamps (absolute
clock), battery and calibration-status columns; the phone 'Gain' column (logger setting, '-inf' until the first light
reading).
"""
from __future__ import annotations

import io
import os
import zipfile

from .common import motion_item, summarise_kind, write_deposit_report

TASK = 'standstill'
ZIP = 'fNIRS.zip'
NIRS_TSV = 'fNIRS/fnirs_data/timeseries_standstill_348.tsv'
PHONE_TSV = 'fNIRS/session_data/phone_348_raw.tsv'
PHONE_OFFSET_S = 134.0          # release README section 4/5 and session_av/README.md
PROBES = ('25054', '25055')
PHONE = [  # column, type, component, units, sampling note, description
    ('time', 'LATENCY', 'n/a', 's', 'n/a', 'seconds from the phone logger start (phone clock); phone t = 0 is 134 s into '
     'the fNIRS recording per the release README (measured by the authors from the signals)'),
    ('gFx', 'ACCEL', 'x', 'g', 51, 'accelerometer, total specific force including gravity, in g (standard gravity, '
     '9.80665 m/s^2); about 51 Hz'),
    ('gFy', 'ACCEL', 'y', 'g', 51, 'accelerometer, total specific force including gravity, in g; about 51 Hz'),
    ('gFz', 'ACCEL', 'z', 'g', 51, 'accelerometer, total specific force including gravity, in g; about 51 Hz'),
    ('ax', 'ACCEL', 'x', 'm/s^2', 15, 'fused linear acceleration (gravity removed by sensor fusion), m/s^2; advances at '
     'the gyroscope rate of about 15 Hz'),
    ('ay', 'ACCEL', 'y', 'm/s^2', 15, 'fused linear acceleration, m/s^2; about 15 Hz'),
    ('az', 'ACCEL', 'z', 'm/s^2', 15, 'fused linear acceleration, m/s^2; about 15 Hz'),
    ('wx', 'GYRO', 'x', 'rad/s', 15, 'gyroscope angular velocity, rad/s; about 15 Hz'),
    ('wy', 'GYRO', 'y', 'rad/s', 15, 'gyroscope angular velocity, rad/s; about 15 Hz'),
    ('wz', 'GYRO', 'z', 'rad/s', 15, 'gyroscope angular velocity, rad/s; about 15 Hz'),
    ('p', 'MISC', 'n/a', 'hPa', 'n/a', 'air pressure, hPa'),
    ('Bx', 'MAGN', 'x', 'uT', 15, 'magnetometer, microtesla; about 15 Hz'),
    ('By', 'MAGN', 'y', 'uT', 15, 'magnetometer, microtesla; about 15 Hz'),
    ('Bz', 'MAGN', 'z', 'uT', 15, 'magnetometer, microtesla; about 15 Hz'),
    ('I', 'MISC', 'n/a', 'n/a', 'n/a', 'light / illuminance reading of the phone (unit not stated in the release)'),
    ('Azimuth', 'ORNT', 'n/a', 'deg', 'n/a', 'device orientation, azimuth, degrees'),
    ('Pitch', 'ORNT', 'n/a', 'deg', 'n/a', 'device orientation, pitch, degrees'),
    ('Roll', 'ORNT', 'n/a', 'deg', 'n/a', 'device orientation, roll, degrees'),
]


def convert(ctx):
    import numpy as np
    zf = zipfile.ZipFile(os.path.join(ctx.release, ZIP))
    lab = ctx.submap.get('fnirs_data')
    if lab is None or len(ctx.runs) != 1:
        raise ValueError('expected the single fNIRS recording of this copy')
    r = ctx.run_of(lab, None, None, TASK)
    ctx.report['source_files'] = 2
    # ------------------------------------------------ head IMU (same rows as the fNIRS samples)
    with zf.open(NIRS_TSV) as fh:
        lines = io.TextIOWrapper(fh, encoding='utf-8').read().rstrip('\n').split('\n')
    hdr = lines[0].split('\t')
    cols, chans = [], []
    for pr in PROBES:
        for ax in 'XYZ':
            cols.append(hdr.index(f'ACC_{ax}_{pr}_mg'))
            chans.append({'name': f'ACC_{ax}_{pr}', 'component': ax.lower(), 'type': 'ACCEL', 'tracked_point': f'probe{pr}',
                          'units': 'mg', 'description': f'headband accelerometer, probe {pr}, {ax} axis, milli-g '
                          f'(1000 mg = 1 g; release column ACC_{ax}_{pr}_mg)'})
        for ax in 'XYZ':
            cols.append(hdr.index(f'GYR_{ax}_{pr}'))
            chans.append({'name': f'GYR_{ax}_{pr}', 'component': ax.lower(), 'type': 'GYRO', 'tracked_point': f'probe{pr}',
                          'units': 'deg/s', 'description': f'headband gyroscope, probe {pr}, {ax} axis, degrees per second '
                          f'(release column GYR_{ax}_{pr})'})
    rows = []
    for ln in lines[1:]:
        f = ln.split('\t')
        rows.append(tuple(f[c] for c in cols))
    acc = np.array([[float(x[k]) for k in (0, 1, 2)] for x in rows])
    nirs_n = int(len(rows))
    it = motion_item(ctx, lab, TASK, 'brite', rows, chans, 75.0,
                     sidecar={'TrackingSystemName': 'Artinis Brite headband, built-in 6-axis IMU of both probes',
                              'Manufacturer': 'Artinis', 'RecordingDuration': round(nirs_n / 75.0, 3),
                              'SamplingFrequencyEffective': 75.0, 'MissingValues': 'n/a'},
                     source=f'{ZIP}!{NIRS_TSV} (ACC/GYR columns)',
                     sync_result={'verdict': 'same clock', 'reason': 'same rows as the fNIRS samples of this copy'},
                     note='rows are the fNIRS samples: motion sample k is fNIRS sample k')
    norm = np.linalg.norm(acc, axis=1)
    it['units'] = {'acc_probe25054_norm_mg_median': float(np.median(norm)), 'acc_probe25054_z_mg_median': float(np.median(acc[:, 2]))}
    # ------------------------------------------------ chest phone IMU (interleaved log, own clock)
    with zf.open(PHONE_TSV) as fh:
        plines = io.TextIOWrapper(fh, encoding='utf-8').read().rstrip('\n').split('\n')
    phdr = plines[0].split('\t')
    idx = [phdr.index(c[0]) for c in PHONE]
    prow = [tuple(ln.split('\t')[k] for k in idx) for ln in plines[1:]]
    t = np.array([float(x[0]) for x in prow])
    if not np.all(np.diff(t) > 0):
        raise ValueError('phone time column is not strictly increasing')
    rate = round((len(t) - 1) / (t[-1] - t[0]), 3)
    pch = [{'name': c[0], 'component': c[2], 'type': c[1], 'tracked_point': 'chest', 'units': c[3],
            'sampling_frequency': c[4], 'description': c[5]} for c in PHONE]
    gf = np.array([[float(x[k]) for k in (1, 2, 3)] for x in prow])
    it2 = motion_item(ctx, lab, TASK, 'phone', prow, pch, rate,
                      sidecar={'TrackingSystemName': 'chest-worn smartphone (interleaved sensor log)', 'Manufacturer': 'Samsung',
                               'ManufacturersModelName': 'Galaxy S23', 'SoftwareVersions': 'Physics Toolbox Sensor Suite',
                               'SamplingFrequencyEffective': rate, 'RecordingDuration': round(float(t[-1]), 3),
                               'MissingValues': 'n/a'},
                      source=f'{ZIP}!{PHONE_TSV}',
                      sync_result={'verdict': 'documented offset', 'offset_s': PHONE_OFFSET_S,
                                   'reason': 'no shared clock; phone t = 0 is 134 s into the fNIRS recording per the release '
                                             'README (signal cross-correlation by the authors)'},
                      note='SamplingFrequency is the mean row rate of the interleaved log; every row has its own time in the '
                           'LATENCY channel; the Gain column is not added')
    it2['units'] = {'gF_norm_g_median': float(np.median(np.linalg.norm(gf, axis=1)))}
    ctx.report['skipped'] += [
        {'source': f'{ZIP}!fNIRS/session_data/watch_348.tsv', 'reason': 'heart rate and uncalibrated skin temperature at 1 '
         'Hz; the time origin of the watch log relative to the fNIRS recording is not documented (the session log holds no '
         'timing), so a physio StartTime cannot be stated'},
        {'source': f'{ZIP}!fNIRS/session_av/ and the audio/video feature tables of session_data/', 'reason': 'audio and '
         'video are not deposited'},
        {'source': f'{ZIP}!{NIRS_TSV} timestamp, battery and calibration columns', 'reason': 'absolute clock and device '
         'status columns, not motion'},
        {'source': f'{ZIP}!{PHONE_TSV} column Gain', 'reason': "logger gain setting, not a motion signal ('-inf' until the "
         "first light reading)"}]
    sm = summarise_kind(ctx, 'Motion')
    write_deposit_report(ctx, 'Motion', {'phone_offset_to_fnirs_s': PHONE_OFFSET_S})
    section = f"""## Motion (added to this copy)

- {sm['n']} motion recordings were added under sub-{lab}/motion/ for the single fNIRS run (task standstill), from the release file fNIRS.zip:
  - tracksys-brite: the built-in 6-axis IMU of both headband probes (accelerometer ACC and gyroscope GYR, x/y/z, probes 25054 and 25055; 12 channels), from the columns of fnirs_data/timeseries_standstill_348.tsv. These are the same rows as the fNIRS samples (75 Hz, {nirs_n} samples), so motion sample k is fNIRS sample k. Units from the release channel map: milli-g (1000 mg = 1 g; median acceleration norm of probe 25054 {it['units']['acc_probe25054_norm_mg_median']:.0f} mg at rest) and degrees per second.
  - tracksys-phone: the chest-worn phone IMU of the same session (session_data/phone_348_raw.tsv, {len(prow)} rows over {t[-1]:.1f} s): accelerometer gF* in g (median norm {it2['units']['gF_norm_g_median']:.3f} g), fused linear acceleration a* in m/s^2, gyroscope w* in rad/s, magnetometer B* in microtesla, orientation in degrees, air pressure (hPa) and the light reading as MISC. The log is interleaved: each row is one sensor update and the other columns hold their last value, as logged; the time column is the LATENCY channel, and SamplingFrequency is the mean row rate ({rate} rows/s; accelerometer about 51 Hz, fused, gyroscope and magnetometer about 15 Hz per the release).
- Values are the release's text values, unchanged.
- Sync: the headband IMU shares the fNIRS clock (same file and rows). The phone has no shared clock with the fNIRS: the release README states that phone t = 0 is {PHONE_OFFSET_S:.0f} s into the fNIRS recording, measured by the authors from the signals (cross-correlation of the instantaneous cardiac frequency, r = 0.76, and of band-limited speed envelopes, r = 0.63); add {PHONE_OFFSET_S:.0f} s to the phone LATENCY to place it on the fNIRS time axis.
- Not added: the smartwatch file session_data/watch_348.tsv (heart rate and a skin temperature that the release dictionary calls uncalibrated, 1 Hz), because its time origin relative to the fNIRS is not documented (the session log is the diary row and holds no timing); the probe timestamp, battery and calibration-status columns; the phone's Gain column (a logger setting); and the audio and video files with their feature tables.
"""
    old = ("- Head IMU (ACC/GYR of both probes), probe timestamps and battery columns, the synchronised session streams "
           "(session_data/: phone, watch, audio, video features) and the audio/video media (session_av/, including face "
           "video) are not included; they remain available from the source.")
    new = ("- Probe timestamps and battery columns, the watch, audio and video feature streams of session_data/ and the "
           "audio/video media (session_av/, including face video) are not included; they remain available from the "
           "source. The head IMU (ACC/GYR of both probes) and the chest phone IMU (session_data/phone_348_raw.tsv) are "
           "included (section 'Motion (added to this copy)').")
    changes = ("- Added motion: the headband IMU of both probes (tracksys-brite, same rows as the fNIRS samples) and the "
               "chest phone IMU of the same session (tracksys-phone, own clock, documented 134 s offset) under "
               f"sub-{lab}/motion/; code/modalities/ (converter and report); README section 'Motion (added to this copy)'; "
               "dataset_description GeneratedBy entry for the conversion.")
    return {'modalities': ['Motion'], 'readme_section': section, 'readme_replace': [(old, new)], 'changes': changes,
            'proposed_name': None}   # the deposit name already says 'synchronous head IMU'
