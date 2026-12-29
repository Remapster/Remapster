import json
s=open('scratch/draw.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("1101,937 1096,934 1082,935 1070,934 1060,931","1101,937 1096,940 1080,940 1064,938 1057,931")
r("1101,937 1108,950 1113,943 1116,937","1101,937 1105,944 1107,949 1110,949 1113,943 1116,937")
r("1174,922 1168,919 1162,916 1168,913 1175,911","1174,922 1168,921 1163,918 1163,915 1168,912 1175,911")
open('scratch/draw.py','w').write(s)
D,R=["decorator","reviewer"],["reviewer"]
def h(i,f,t,b,m=0):
    e=dict(id=i,text=t,applies_to={"box":b})
    e["for"]=f
    if m:e["meant"]=True
    return e
sh="A small shelf 2 to 4 yalm under the hall floor, at the rim of a cleft. The heights show no way back up. The ledge round it is meant, and so is the cut-off floor."
json.dump([
h("clefts-as-pits",D,"The five clefts are pits (W-12): bottoms at -41 to -54 yalm, no way down found. They are drawn only as far as the neck behind the hall wall, ending in a point like the cracks on the game map; the data runs on further behind the rock. A known difference from both.",[976,866,1200,1138]),
h("shelves-north",D,sh,[1100,936,1132,952],1),
h("shelves-east",D,sh,[1160,910,1179,940],1),
h("shelves-south-west",D,sh,[996,1100,1020,1139],1),
h("drop-west-tunnel",D,"Ledge across the whole tunnel, meant: 6 to 7 yalm down from east to west, with an overhang, so one way. The game map does not show it. It wants the one-way arrow (E-09).",[974,981,982,1002]),
h("drop-east-tunnel",D,"Ledge across the whole tunnel, meant: 6 to 7 yalm down from south to north, with an overhang, so one way. The game map does not show it. It wants the one-way arrow (E-09).",[1108,1038,1130,1046]),
h("north-wall-foot",R,"The wall is drawn about 5 px south of the traced line on purpose: a narrow rock shelf about 3 yalm high runs along it, and the floor ends at its foot.",[1056,928,1102,943]),
h("spires",D,"Free-standing rock spires in the halls, about 4 yalm wide, are left out as small things (W-08); the game map has none. Centres: 1145,892; 1137,917; 1024,964; 1050,1079; 1015,1129; 1022,1161.",[1010,885,1152,1168]),
h("open-passages",D,"The game map closes the three tunnel ends with a line; they are passages to 129/2, 129/5 and 129/6 and stay open. The floor past them is a straight piece of 36 px, not measured.",[980,1020,1260,1255]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: map 129/1, Ghoyu's Reverie, round r0

There were no remarks and no findings.

## Drawn
- Both halls and the tunnels, on level 0. All ground is rock, so all walls are natural.
- The three passages (129/2, 129/5, 129/6) are open, with a short piece of floor past each.
- A ledge across the north-west tunnel and one across the tunnel between the halls (drop-west-tunnel, drop-east-tunnel).
- The five clefts as pits, each ending in a point behind the wall (clefts).
- Ledges round the small shelves at the rims of three clefts.
- The south wall of the north-west tunnel is closed (wall-gap-west-tunnel).

## Moved or left out on purpose
- The north wall at x 1057 to 1101 lies about 5 px south of its traced line, at the foot of a narrow rock shelf.
- Left out: the far ends of the clefts, the two rock shelves high on the walls (rock-shelves), and the free-standing rock spires in the halls. The shell is left to the decorator.

## Unsure
- Whether the clefts should be pits this strong, as the game map shows only cracks.
- Whether the small shelves at the cleft rims are worth their ledges. They are true drops of 2 to 4 yalm, but the lines stand close together.
- Whether the spires should show.
- The floor past the passages is straight; its true course on the other maps was not measured.
""")
