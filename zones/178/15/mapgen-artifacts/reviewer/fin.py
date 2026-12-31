import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The spiral stairs now show that they go on up: a short dashed arc runs on along the inner rim past the line at x 1024, and that line stays. The rest of the map is simple, closed and true to the data and the game map. Only the two low blemishes for compose are left."
d["remarks"]={"decorator:spiral-goes-on-up":"followed"}
d["changes"]=[
 {"id":"F002","status":"open","why":"The end of the low way is as before: a hard seam at x 1024 and both walls cut off square."},
 {"id":"F008","status":"open","why":"The shadow is as before: nearly gone south of the north platform, even all round the south one."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, 178/15, The Shrine of Ru'Avitau

All 27 cells are looked at. The remark spiral-goes-on-up is followed, and there is no new finding. F002 and F008 (both compose, low) are as they were. Nothing sends the map back.

## The remark

The dashed arc runs from the line at x 1024 along the inner rim to about (1007, 1078), some 55 degrees. The line stays. The outer rim has no dashes, and that is right: a wall stands there up to (984, 1047), and after it the low way opens, where people walk through.

## Routes

- The Celestial Nexus to 178/1: from the open end at (1024, 896) by H-7, G-7, G-8 and H-8 to the foot of the stairs at the west, round by H-9 to the top at (1024, 1051). It reads well. The dashes say that the stairs go on past the line.
- From the top of the stairs to the low floor (H-8): the line shows the 12 yalm drop. It needs no red arrow, as the stairs in the same room lead back up (E-09).
- East hall to the north warp platform: K-8, J-8, J-7, I-7, H-7. Open all the way, and the steps show the way up.
- West hall to the south warp platform: E-8, F-9, F-10, G-10, H-10. Open all the way, and the steps show the way up.
- The two halls have no walked way to the rest of the map. The handoffs west-hall-apart and east-hall-apart say so; people come and go by the warp platforms.

## For the editors, from compose

- F002: the way to The Celestial Nexus stops at x 1024 with a hard seam and walls cut off square, instead of fading out (E-02).
- F008: the shadow round the north warp platform is nearly gone at its south side, though the drop is the same all round (H-06).

## Unsure

- The Dungeon page wants spiral stairs open at their end, with no line across (E-03). Here the line at x 1024 stays, as the remark by Bev asks and the game map draws it. An editor's word would settle it for good.
- Whether the dashes and stair lines match those on 178/1: this folder shows only this map.
- The spiral's stair lines are evenly spaced; the real steps were not counted.
""")
