#!/usr/bin/env bash
# Re-run the BIDS conversion of zenodo_21638584 from a local copy of the source release (converter commit 518b640682).
# usage: bash code/conversion/run.sh <deposit root (this dataset)> <new output dir> <source release dir> [work dir]
# The census_row.json input is not included in this repository, so this script is for reference.
# Needs python 3.12 with code/conversion/requirements.txt. The converter reads the census record of the release
# (code/conversion/inputs/); reproduce.py points it at <source release dir> instead of the campaign path
# (<PATH_TO_DATA>). Archives are staged (extracted) into the work dir. Output is a new BIDS tree; compare with this one.
set -euo pipefail
ROOT=$(cd "$1" && pwd); OUT=$2; SRC=$(cd "$3" && pwd); WORK=${4:-$(mktemp -d)}
HERE=$ROOT/code/conversion
cd "$HERE/scripts"
python "$HERE/reproduce.py" --id zenodo_21638584 --source "$SRC" --inputs "$HERE/inputs" \
  --out "$OUT" --work "$WORK" --config "fnirs_bids/configs/zenodo_21638584.json" --commit 518b640682
