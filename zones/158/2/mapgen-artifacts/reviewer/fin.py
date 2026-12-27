import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({
"I-9":"hall lobe whole; the drop in the south-east chamber has its line and shadow, joined to wall and well; clean",
"J-9":"treads end on the uneven wall and the well's line; clean",
"I-10":"stairs and wall even out without gaps; clean",
"J-10":"well closed and filled up to its line, treads inside; clean"})
d['summary']="The floor is now natural ground and all walls are uneven lines, which fits the rock the game shows, and shapes, openings and joints held. Every way is open. One small blemish is left for compose, where the way to 158/1 fades out."
d['changes']=[
{"id":"F001","status":"fixed","why":"All four floors are natural ground and all listed walls and ledges are natural lines; corners, mouths and wells are still joined and open as before, and no floor shows outside a line."},
{"id":"F002","status":"fixed","why":"As a natural line, ledge-1 now runs to a point at its free end at (1197, 832)."},
{"id":"F003","status":"fixed","why":"The floor's east side lies on ledge-2 from the well down and the wedge of paper is gone. The unfaded strip that is left is compose's and has a finding of its own."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
