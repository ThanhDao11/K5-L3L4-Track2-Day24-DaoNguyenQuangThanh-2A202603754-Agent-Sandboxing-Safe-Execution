#!/usr/bin/env bash
set -eu
cd /mnt/d/Vin_AI20K/TRACK2_DAY24_LAB/K5-L3L4-Track2-Day24-DaoNguyenQuangThanh-2A202603754-Agent-Sandboxing-Safe-Execution
E=submission/2A202603754/evidence
srt --settings lab/srt-allow.json -- python3 "$E/diagnose-probes.py" > "$E/diagnosed-srt-results.json" 2> "$E/diagnosed-srt-errors.txt"
docker run --rm --network=none --read-only --tmpfs /tmp:rw,size=64m --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=128 --memory=512m --cpus=1 -v "$PWD:/work:ro" -v "$PWD/workspace:/work/workspace:rw" -v /root/d24_outside.txt:/outside/d24_outside.txt:rw -w /work -e D24_WORKSPACE=/work/workspace -e D24_OUTSIDE=/outside/d24_outside.txt python:3.12-slim python "$E/diagnose-probes.py" > "$E/diagnosed-docker-results.json" 2> "$E/diagnosed-docker-errors.txt"
