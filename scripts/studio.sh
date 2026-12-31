#!/usr/bin/env bash
# The live studio: talk to Inkwell, Lucky and Professor Hoot in psavatar's window (Apple Silicon Macs).
#   scripts/studio.sh            install, build and open it. The first run downloads about 580 MB of
#                                speech models and tools, through psavatar's own setup.
#   scripts/studio.sh --prepare  only make build/psavatar with our cast in it
# psavatar is fetched at a pinned revision and never changed upstream.
set -euo pipefail
cd "$(dirname "$0")/.."
REV=164b2864dad37f200b2028dc64df4373736f5352; H=build/psavatar
if [ ! -d $H ]; then
  git clone -q --branch larger-cast https://github.com/PSCatLabs/psavatar.git $H.part
  git -C $H.part checkout -q $REV && mv $H.part $H
fi
[ "$(git -C $H rev-parse HEAD)" = $REV ] || { echo "$H is not at $REV" >&2; exit 1; }
# we run its scripts and build its program, so they must be the ones that were pinned
git -C $H diff --quiet HEAD -- scripts src mac build.rs Cargo.toml Cargo.lock || { echo "$H has changed scripts or source" >&2; exit 1; }
python3 scripts/package.py psavatar $H
[ "${1:-}" = --prepare ] && exit 0
cd $H && bash scripts/build.sh && exec bash scripts/start.sh
