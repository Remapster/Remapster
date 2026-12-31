import json, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "out/review-delta.json"
d = json.loads(p.read_text())
d["summary"] = ("One flat, empty, round arena with a closed rim of 32 straight sides, as the data has it; no exit, landmark or name is known, and none is drawn. "
  "The rim follows the unseen wall and is joined all round. No findings; whether the floor is laid or natural cannot be told from the data.")
d["coverage"]["D-8"] += "; the flat floor at height 0 outside the rim is unseen, out of reach behind the unseen wall, and rightly left out (T-06)"
p.write_text(json.dumps(d, indent=1) + "\n")
