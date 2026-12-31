#!/usr/bin/env bash
# lines "CELL: words" on stdin -> review-delta.json
python3 -c '
import sys,json
print(json.dumps({"coverage":dict(l.rstrip("\n").split(": ",1) for l in sys.stdin if l.strip())}))' | python3 scratch/add.py
