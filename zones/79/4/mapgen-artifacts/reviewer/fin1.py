import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"F-8":"open strait, unchanged","G-8":"wall-1 and ledge-6 meet; the shelf along the foot of wall-1 is about 7 to 10 px wide and 2 yalms high, so it needs no line; coast and bushes unchanged","G-9":"tunnel end, exit arrow and bushes unchanged and clear of each other"})
d['summary']="Both wall faults in the hollow are put right: the inner hill and the south-east wall follow the hedges, as on the game map, and the two red arrows now show the only ways between the south and the north half. Nothing else on the map changed. What stays is low: F003 for compose, and a small pocket of floor behind a hedge in the south wall."
d['remarks']={}
d['new']=[{"role":"cartographer","cell":"H-8/b3","box":[974,1036,1002,1058],"ids":["wall-1"],"severity":"low","category":"correctness",
"title":"wall-1 has a pocket about 12 px too deep between ledge-7 and ledge-5",
"text":"Between ledge-7 and ledge-5 wall-1 runs by (981, 1052) and (990, 1053), but reachable.geojson ends at about y 1040 there, for x 981 to 998, and the game map draws its wall at about y 1044. The heights are flat (15.4 to 15.9 yalm), as at the other hedges. It shuts or opens no way. Right is wall-1 along about y 1041 to 1044 between the two ledges, which then end on it. The strip at the foot of wall-1 in the west, x 938 to 948, which the handoff hollow-west-strip names too, can stay: it is a shelf about 2 yalms high and 7 to 10 px wide."}]
d['changes']=[
{"id":"F003","status":"open","why":"the floor of the east basin still stops at y 924 (x 1159 to 1190) in a hard straight line; compose has not changed it"},
{"id":"F005","status":"fixed","why":"wall-8 follows the hedge down to y 1008 and meets ledge-6 at (976, 969) and ledge-4 at (1030, 1008) without a gap; the land behind it is bare paper and the arrow one-way-2 is unchanged"},
{"id":"F006","status":"fixed","why":"wall-7 follows the edge of the reached floor and the game map's line from ledge-3 down to the tunnel's mouth; ledge-3 ends on it and the mouth is open"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
q='out/report.md'; s=open(q).read()
a=s.index('## Routes'); head="""# Review r1 of 79/4, Caedarva Mire (regeneration ticket #2010)

Both findings of r0 are fixed: the inner hill (F005) and the south-east wall (F006) follow the hedges, close to the game map's lines. The red arrow of the remark h8-north-drop-arrow is unchanged. `gone.md` lists two pieces of wall as gone; they are the two that had to move. Open and low: F003 (compose), the east basin's hard straight floor edge at y 924, and a new one for the cartographer, a small pocket of floor behind a hedge in wall-1 (H-8).

"""
s=head+s[a:]
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("the map shows a way round the east end of ledge-6, but a hedge shuts it. Raised. People only come down here, over the ledge with the red arrow.","shut for people who come from the south, as ledge-6 runs from wall to wall. People only come down here, over the ledge with the red arrow. Cleared up since r0 (F005).")
r("This is the only way north. The shelf beside it is drawn too wide. Raised.","This is the only way north. It leads round the south end of ledge-4, about 9 px wide there; the heights show a smooth slope, so the gap is real. Cleared up since r0 (F006).")
r("for the shelf in the south-east there is no remark, only the other three.","for the south-east wall there is no remark, only the other three.")
r("such as the east side of the inner hill. I did not raise these; they shut or open no way.","such as the east side of the inner hill and the foot of wall-1 in the west, where the heights show a low shelf. I did not raise these; they shut or open no way.")
r("- **hills-stay","- **ledge-18**: a stroke of 6 px below the hill's corner at (985, 1007). The drop does go on there, so I let it stand, though it is so short that it may read as a slip of the pen.\n- **hills-stay")
r("41 beside walked floor","40 beside walked floor")
open(q,'w').write(s)
