# Motion conversion

The converter in `scripts/fnirs_modal/datasets/zenodo_21638584.py` selects the headband and phone columns. The two probes share the fNIRS time base. The phone uses its own clock.

`motion_report.json` lists the two streams, sample counts, sensor types, acceleration checks, synchronization evidence and exclusions. The reported duration in seconds is the number of rows divided by the sampling frequency, as computed in `scripts/fnirs_modal/datasets/common.py`. For the interleaved phone log, the sidecar instead gives the final timestamp relative to logger start. Use the phone time column for alignment.

The converter snapshot comes from commit `bbec9f3add`. The original path configuration and test suite are outside this snapshot.
