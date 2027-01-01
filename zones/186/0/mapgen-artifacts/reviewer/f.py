import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The two names of the ways into Dynamis are gone and the way out to Bastok Mines has its name. The four closings and the five building names that were taken out stay right. Nothing is open."
d["changes"]=[{"id":"F001","status":"fixed","why":"Both labels are gone with leaders and dots, in labels.json and on the finished map at K-8, L-8, H-9 and I-9; the floor there is whole."},
{"id":"F002","status":"fixed","why":"Bastok Mines stands east of the Mog Court in the door type, with no arrow. Its dot lies on clear floor 27 px from the marker, and its leader crosses the east wall only. Whether people only arrive there is a question for the editors, in the report."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
a=s.index('Two findings'); b=s.index('The rest is right')
s=s[:a]+"""Nothing is open. Both findings of r0 are fixed:

- F001: "Dynamis - Bastok" and "Dynamis - Bastok [D]", which came over from Bastok Mines, are gone.
- F002: the way out to Bastok Mines (Mog Court, K-8) has its name.

"""+s[b:]
s=s.replace("# Review r0","# Review r1")
s=s.replace(" Raised: Dynamis - Bastok [D] beside the steps."," The name beside the steps is gone (F001).")
s=s.replace("Raised: the name there is this map's own, and the way out to Bastok Mines has none.","The name Bastok Mines marks the way out (F001, F002).")
s=s.replace("If people only arrive there, N-02 wants no name.","If people only arrive there, N-02 wants no name: then `door.bastok_mines` goes.")
open(p,'w').write(s)
