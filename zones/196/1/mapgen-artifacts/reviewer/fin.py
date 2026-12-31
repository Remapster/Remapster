import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-10']="entrance tunnel and the exit to Konschtat Highlands open and fading, name and arrow beside it; clean"
d['summary']="The three changed remarks are drawn: raised ground in the great hall is bare paper, the ways to the three doors bend and run on past the deck, and the bridge steps back. Every tunnel, chamber and fork of the game map is there, and both exits are open and named. Only low matters of tone and fading are left, all for compose."
d['remarks']={
"cartographer:hall-raised-ground-paper":"followed: the four mounds, both side platforms and the west rock bank hold bare paper, with full outlines",
"cartographer:north-ways-bend":"followed in course, width, dashes and length to y 760; the fade at the ends is missing, paler dashes stand in for it. That is compose's, see F001",
"cartographer:bridge-out-of-reach":"followed: the bridge has half-strength lines and keeps its place, shape and floor"}
d['new']=[{"role":"compose","cell":"H-7/a3","box":[946,896,1040,906],"ids":[],"severity":"low","category":"wrong",
"title":"faint lighter patches on the hall floor at the foot of both terraces",
"text":"On the hall floor just north of the terraces lies a slightly lighter patch with an angular edge that follows no line: in the west from about (948, 900) by (953, 897) to (968, 896), in the east from about (1020, 903) to (1038, 902). In the data the steep rock at the terraces' foot starts there, at 52 yalm in the west against 40 on the hall floor, so its height seems to have got into the tone. The hall floor is one area and should keep one flat tone up to the terrace edge (H-02), apart from the soft shadow. Also in: G-7."}]
d['changes']=[
{"id":"F001","status":"open","why":"The strips still lie on the north deck in another tone. The ways now run on to y 760, past the deck's wall, with paler dashes there, but floor and dashes still stop hard at y 760 and do not fade out, as E-02 and north-ways-bend ask."},
{"id":"F002","status":"fixed","why":"The mounds have no floor any more, only bare paper of one tone; the patches are gone in all of them."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 196/1, Gusgen Mines, regeneration ticket

All three changed remarks are drawn. F002 is fixed. F001 stays open and one finding is new, both low and for `compose`.

## Routes

- Konschtat Highlands to the crossing in the south: H-10, H-9. Clear.
- That crossing to Oldton Movalpolos: H-9, I-9. Clear; the exit is open, though the game map rounds it shut.
- Crossing north to the two side chambers: H-9, H-8, G-8. Clear, both are dead ends as on the game map.
- Middle tunnel to the landing and down the stairs to the hall floor: H-8, H-7. Clear at zoom 2; the turns of the stairs are lint's four loose ends.
- Hall floor to the three doors of 196/15: H-7, H-6, G-6. The bridge no longer reads as a wall. The solid deck edge crosses each way at y 810; the dashes behind it show that the way goes on.
- West loop: G-9, G-8, G-7, G-6 to the north deck, with the branch to the west pool in F-7 and the one to the south terrace. Clear.
- East loop: I-9, I-8, I-7, I-6 to the north deck, with the branch to the east pool in J-7 and the one to the south terrace. Clear.
- West terrace to east terrace under the landing: H-7. Clear, dashed sides.

## Unsure of

- **The ends of the three north ways.** The cartographer says compose cannot fade them, as the deck's edge closes the mouths, and used paler dashes. I left the missing fade with compose in F001.
- **The deck edge over the three doors.** Right by the style guide, but a player may still read it as a dead end.
- **The new tone patches** are faint and show only close up. The cause I name, the rock at the terraces' foot, is a guess from the heights.
- **The course of the bent ways** I checked against the remark only; the data of 196/15 is not in this folder.

The other lines of the checks need no change: the three lever posts are no doors across a way, and the drops I looked at in the hall are rock and carts at the walls. `stops.geojson` lists no drop people can take, so no red arrow is missing.
""")
