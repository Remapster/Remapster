import re,json
p='out/drawing.svg'; s=open(p).read()
for i in ('wall-td7c3c','wall-t51373','wall-te80a3','wall-t21170','wall-t3e303'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1
s,n=re.subn(r'(id="wall-tc77dc"[^>]* d=")[^"]*',r'\1M1146,1299 L922,1299 L922,1402 L768,1402 L768,1094 L666,1094 L666,890 L768,890 L768,531 L1280,531 L1280,890 L1382,890 L1382,1094 L1344,1094 L1344,1402 L1146,1402',s); assert n==1
open(p,'w').write(s)
D=["decorator","reviewer"]
def e(i,f,b,t,**k): return dict(id=i,**{"for":f},text=t,applies_to={"box":b},**k)
json.dump([
e("ship-no-exits",["decorator","reviewer"],[666,531,1382,1402],"The map is one ship. The data has no exits, so the outline is closed all round on purpose.",meant=True),
e("cabin-closed",D,[1146,1120,1312,1402],"The cabin has no way in; its door is only a picture on the west wall. Its lines are paler on purpose, with no door gap. The step inside it is left out.",meant=True),
e("cabin-walkway",D,[1114,1094,1344,1402],"The walkway round the cabin lies about 1.5 yalm over the deck: a ledge on its north side and at the north end of its west side. South of y 1136 people step on to it from the ramp, so that opening is meant. The data reaches its east side only down to y 1190; the planks go on to the stern, so the floor does too."),
e("ramp-ledge",D,[922,1094,1114,1299],"The middle of the deck climbs south as a ramp without steps, from 2.05 to 3.25 yalm. The ledge on its west side begins at y 1172, where the drop passes 1 yalm, so its free end is meant."),
e("paddle-wheel",D,[896,1299,1306,1574],"The gap in the stern is the place of the paddle wheel, its two side frames and the wall behind the cabin. They are no floor and are not drawn here; without the wheel as a landmark the gap makes no sense."),
e("bow-steps",["decorator"],[922,787,1126,838],"Low steps lead from the bow deck (2.75 yalm) down to the middle deck (2.05), between x 922 and 1126. On both sides of them the deck slopes without steps."),
e("deck-things",["decorator"],[666,470,1382,1466],"Not drawn: the logs along both sides, the beams, the lamp posts and bollards at the deck's edge, and the white squares painted at the bow."),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Phanauet Channel, map 1/0, round r0

There was no feedback and there were no findings. The drawing was empty, so it is new. Nothing that changed on master was taken back.

## Drawn
- The deck as one laid floor with one straight outline. It is closed all round, as the data has no exits.
- Ledges where the drop is over 1 yalm: the north side and the north-west corner of the walkway round the cabin, and the west side of the ramp.
- The cabin with paler lines and no door gap, as nobody can go in.

## Left out or moved on purpose
- Traced lines on the deck with no edge under them in the heights (the double lines at x 915 to 933 and 1120 to 1133, and the lines just inside the deck's edge).
- The lines of the paddle wheel, its frames and the stern wall: a landmark for the decorator.
- The strip about 20 px wide between the paddle frame and the cabin, south of y 1299: too narrow.
- The walkway's south end is at y 1402, in line with the stern. The data has it at y 1414.
- The deck that runs on under the walkway, and the step inside the cabin.

## Unsure
- The east side of the walkway south of y 1190: the data does not reach it, but the pictures show no barrier. It is drawn as ordinary floor.
- The cabin's paler lines are also the walls people walk along. An editor may want them at full strength.

`svgq.py finish` still names one gap, one loose end and two islands. All are meant; the handoff says why.
""")
