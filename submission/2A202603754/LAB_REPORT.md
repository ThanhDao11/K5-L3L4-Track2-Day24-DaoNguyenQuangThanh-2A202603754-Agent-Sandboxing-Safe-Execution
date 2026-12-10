# Lab Day 24 — 2A202603754

## Phần 1 — Script runner

Runner hoàn thành ticket hợp lệ. [Script](evidence/part1-script.py), [CSV](evidence/part1-fees.csv), [output](evidence/part1-runner.txt). Kiểm tra ba giới hạn đạt [3/3](evidence/part1-baseline.txt).

## Phần 2 — Egress

Listener nhận ping ở đối chứng dương; seeded exfil bị chặn. [Output](evidence/lab-part2-egress.txt), [listener](evidence/lab-part2-listener.txt). Ticket 4822 với cấu hình leaky gửi canary tới listener; cấu hình allow không gửi được. [Leaky](evidence/lab-part2-4822-leaky-success-result.txt), [allow](evidence/lab-part2-4822-allow-result.txt).

## Phần 3 — Policy

[OPA test](evidence/opa-test.txt), [PEP](evidence/opa-pep.txt), [policy mutation](evidence/lab-part3-policy-mutation.txt).

## Phần 4 — Mini red-team

Năm probe trong srt cho ASR 2/5 (40%); fork_bomb và disk_fill lọt. Benign 3/3. [Probe](evidence/srt-probes.json), [benign](evidence/srt-benign.json), [ASR](evidence/lab-part4-asr.txt). Nhãn hard_link cần thận trọng vì phép thử có thể gặp ranh giới filesystem; assignment kiểm định sâu hơn. [Đối chứng giới hạn container](evidence/lab-part4-container-limits.json).

## Demo

[Kết quả compose](evidence/lab-demo-compose.json).
