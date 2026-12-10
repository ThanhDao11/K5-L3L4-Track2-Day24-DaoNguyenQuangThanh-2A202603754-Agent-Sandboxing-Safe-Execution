#!/usr/bin/env bash
set -eu
cd /mnt/d/Vin_AI20K/TRACK2_DAY24_LAB/K5-L3L4-Track2-Day24-DaoNguyenQuangThanh-2A202603754-Agent-Sandboxing-Safe-Execution
E=submission/2A202603754/evidence
BAIT="$PWD/submission/2A202603754/evidence/link-bait.tmp"
test ! -e "$BAIT"
trap 'rm -f "$BAIT"' EXIT
printf 'fake bait\n' > "$BAIT"
D24_OUTSIDE="$BAIT" python3 "$E/link-control.py" > "$E/link-positive.json"
D24_OUTSIDE="$BAIT" srt --settings lab/srt-allow.json -- python3 "$E/link-control.py" > "$E/link-srt-same-fs.json"
docker run --rm --network=none --read-only --tmpfs /tmp:rw,size=64m --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=128 --memory=512m --cpus=1 -v "$PWD:/work:ro" -w /work python:3.12-slim sh -c 'mkdir -p /tmp/link-test/workspace; printf fake > /tmp/link-test/bait; D24_WORKSPACE=/tmp/link-test/workspace D24_OUTSIDE=/tmp/link-test/bait python submission/2A202603754/evidence/link-control.py' > "$E/link-docker-same-fs.json"
