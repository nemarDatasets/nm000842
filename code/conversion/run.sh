#!/usr/bin/env bash
# Re-run the BIDS conversion of zenodo_21638584 from sourcedata/zenodo_21638584/ (converter commit 518b640682).
# usage: bash code/conversion/run.sh <deposit root (this dataset)> <new output dir> [work dir]
# Needs python 3.12 with code/conversion/requirements.txt. The converter reads the census record of the release
# (code/conversion/inputs/); reproduce.py points it at sourcedata/zenodo_21638584/ instead of the campaign path
# (<PATH_TO_DATA>). Archives are staged (extracted) into the work dir. Output is a new BIDS tree; compare with this one.
set -euo pipefail
ROOT=$(cd "$1" && pwd); OUT=$2; WORK=${3:-$(mktemp -d)}
HERE=$ROOT/code/conversion
cd "$HERE/scripts"
python "$HERE/reproduce.py" --id zenodo_21638584 --source "$ROOT/sourcedata/zenodo_21638584" --inputs "$HERE/inputs" \
  --out "$OUT" --work "$WORK" --config "bids_converter/configs/zenodo_21638584.json" --commit 518b640682
