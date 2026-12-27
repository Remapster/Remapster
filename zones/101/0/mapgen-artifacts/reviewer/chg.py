import json, sys, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "out/review-delta.json"
d = json.loads(p.read_text())
i, s, w = sys.argv[1:4]
d["changes"] = [c for c in d["changes"] if c["id"] != i] + [{"id": i, "status": s, "why": w}]
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print([(c["id"], c["status"]) for c in d["changes"]])
