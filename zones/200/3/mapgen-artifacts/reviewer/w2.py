import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map reads at once and follows the game map. The rock column in G-8 is now drawn in its true place, so F001 is fixed. No findings are open."
d['coverage'].update({"H-7":"unchanged: clean outline, both ways south are open","H-8":"unchanged: all ways are open; the free end of wall-1 is the rock spur between two ways"})
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("review r0 of","review r1 of")
r("One finding, for the cartographer: the free-standing rock column at (947, 991), G-8, is not drawn. All 10 cells were looked at.","No open findings. F001, the free-standing rock column at (947, 991) in G-8, is fixed: it is drawn as wall-11. All 10 cells were looked at in r0, and in r1 the six at and round the change.")
r("clear, but the rock column at (947, 991) is missing: raised.","clear. The rock column at (947, 991), raised in r0 (F001), is drawn, and the way reads as open on both sides of it. Walked again in r1.")
a=s.index("- **Rock column, (947, 991).**");b=s.index("- **Red arrow")
s=s[:a]+"- **Rock column, (947, 991).** Drawn at the size of its foot in the height map, about 14 by 7 px. Higher up, in the texture, it is about 12 by 2 px. W-08 on the dungeon page, of 2026-12-30, asks for its outline; the review of 2026-12-27 was older than that.\n"+s[b:]
open(p,'w').write(s)
