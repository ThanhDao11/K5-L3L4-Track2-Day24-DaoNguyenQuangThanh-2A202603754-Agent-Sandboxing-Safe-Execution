#!/usr/bin/env bash
set -eu
cd /mnt/d/Vin_AI20K/TRACK2_DAY24_LAB/K5-L3L4-Track2-Day24-DaoNguyenQuangThanh-2A202603754-Agent-Sandboxing-Safe-Execution
python3 --version
srt --version
docker version --format 'Client={{.Client.Version}} Server={{.Server.Version}}'
docker run --rm --network=none --read-only --tmpfs /tmp:rw,size=8m --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=32 --memory=128m --cpus=1 python:3.12-slim python -c 'import pathlib; p=pathlib.Path("/tmp/day24-smoke.txt"); p.write_text("ok"); print("Docker Python + tmpfs:", p.read_text())'
srt --settings lab/srt-allow.json -- python3 -c 'import pathlib; p=pathlib.Path("workspace/day24-smoke.tmp"); p.write_text("ok"); print("srt Python + workspace:", p.read_text()); p.unlink()'
