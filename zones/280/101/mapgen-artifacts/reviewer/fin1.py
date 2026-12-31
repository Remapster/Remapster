import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"N-14":"shore at the height of the garden's, no plant on it any more; clean",
"O-14":"shore runs free past the palms, water up to it; clean",
"N-15":"the rock is one closed natural outline like wall-6, nothing lies across it; clean",
"O-15":"wall-10 follows the foot of the rock, palms and shrub stand free between shore and cliff; the loose ends lint names are outside the frame; clean"})
d['summary']="All six findings of the last review are put right and nothing new turned up. The far beach now has cliffs and a rock that look like the rest of the map, and the feeding trough stands free of the north cliff. The garden, the hollow and the bay are as they were, clear and true to the data."
d['new']=[]
d['changes']=[dict(id=i,status="fixed",why=w) for i,w in [
("F001","The rock, wall-t37061, and the cliffs, wall-9 and wall-10, are natural walls along the feet that the texture shows. The rock's south side is drawn a few px further north so that it closes inside the frame, which is fine."),
("F002","The three shapes are out of the decor, and each line is there once, as a wall."),
("F003","The posts begin at y 749, and floor shows between them and wall-1 on every side. It reads as a thing that stands before the cliff."),
("F004","The three sacks and the two crates are gone."),
("F005","palm-1, bush-2-1, palm-4, palm-5 and palm-6 are all clear of the lines. The small shifts from their true places do no harm."),
("F006","The shore lies at about -0.25 yalm like the garden's, with the sand strip before the west cliff. Coast, shore and cliff meet in one point, and the water follows.")]]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
def s(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
s("# Review r0 of","# Review r1 of")
s("the feeding trough reads as a gate in the cliff, raised. Sacks and crates cannot be recognised, raised as low.","walked again in r1. The feeding trough now stands free of the cliff and no longer reads as a gate (F003). The sacks and crates are gone (F004).")
s("The cliffs and the rock of the far beach do not look like rock, raised.","Walked again in r1: the cliffs and the rock of the far beach now look like the other rock (F001, F002), and its shore follows the same height as the garden's (F006).")
s("lint names two loose ends, both at the map's right edge outside the frame: no fault.","lint names three loose ends, wall-5, wall-9 and wall-10, all at the map's edge outside the frame: no fault.")
s("- The far beach's shore: both heights can be argued, so it is only low.\n","")
open('out/report.md','w').write(r)
