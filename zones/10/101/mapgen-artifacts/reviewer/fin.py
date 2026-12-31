import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clear and true to the data: the great hall with its pit, the arena under three arms, the two ramps and the entrance hall all read well, and no wall crosses a way. One arrow is missing: the south arm ends in the same open edge as the other two, but only those have one. The rest are blemishes."
c=d['coverage']
c['H-7']="three arm ends over the arena; west and east arrow sit well, the south arm's open edge has none (finding); doors _0ab to _0ae are trap panels"
c['K-10']="hall's corner closed, treads from wall to wall; stair wholly in the low tone, unlike its mirror in E-10 (finding for compose)"
c['L-10']="south-east passage crosses over the ramp, ramp's walls dashed under it; its end closed by a line (E-01); ramp's stair wholly in the low tone (finding for compose)"
d['new']=[
{"role":"decorator","cell":"H-7/c3","box":[1005,890,1043,935],"ids":["ledge-t3cc0a","drop-west-arm","drop-east-arm"],"severity":"medium","category":"missing",
 "title":"The south arm's open end has no red arrow",
 "text":"The three arms at +8 end in the same way over the arena at -8: a flat floor edge without a parapet, 16 yalm above it (seen in the 3D view from 1024,1080 looking north; stops.geojson has the drop along this edge too). The west and the east arm have an arrow, the south arm has none, so the picture says that this one edge cannot be dropped from. The handoff drop-arrows gives as reason that the data knows no way up onto the arm. But the arm, the terrace, the open frame at (936, 1252) and the antechamber are one connected way, drawn with full lines as a part in use, and it leads only to this edge. E-09 asks for the arrow at a drop. Right: a third one-way arrow of the same size at about (1024, 918), pointing north, its head on the arena and clear of the other two. If an editor decides that nobody gets onto this part, its lines become paler (F-03) and the arrow goes."},
{"role":"cartographer","cell":"H-12/b2","box":[986,1448,1062,1556],"ids":["ledge-t962c5","floor-4"],"severity":"low","category":"design",
 "title":"The dais has no floor of its own, so no height tone and no shadow",
 "text":"The dais is 2.2 to 2.6 yalm above the entrance hall and about 75 square yalms large (piece P24 of the brief, level 1, -22.05 to -21.65 over -24.25). It is drawn only as an outline on floor-4, with the same tone inside and outside and no shadow at its foot, so one cannot see whether the box is raised, sunken or a room. H-06 gives every drop a shadow, and H-04 leaves the tone out only under 1 yalm or 40 square yalms. Right: a floor piece for the dais on floor-L1 inside ledge-t962c5, as the brief asks for P24, so that compose sees the drop. If the shadow is still missing then, it is one for compose. Also in: H-11."},
{"role":"decorator","cell":"E-10/a4","box":[580,1305,591,1340],"ids":["stair-west-foot-12","stair-west-foot-14"],"severity":"low","category":"missing",
 "title":"One tread is missing in the west ramp's lower flight",
 "text":"The treads stand 5 to 6 px apart, but between stair-west-foot-12 (x 580) and stair-west-foot-14 (x 591) there is a gap of 11 px. The texture shows the flight going on evenly there. The antechamber covers only the part south of y 1340. Right: a tread at about x 586 from y 1305 to 1340."},
{"role":"cartographer","cell":"H-10/c1","box":[1016,1228,1032,1240],"ids":["wall-t1a78b","wall-tfb7dd"],"severity":"low","category":"design",
 "title":"A thick speck where two walls meet in the middle of the terrace's south line",
 "text":"At (1024, 1234) wall-t1a78b and wall-tfb7dd end on each other in the middle of a straight line, and a short thicker piece shows there, at zoom 1 too. Right: one of the two runs the whole way from x 971 to 1077 and the other ends at the corner."},
{"role":"compose","cell":"K-10/c4","box":[1394,1305,1517,1375],"ids":["floor-1","floor-2"],"severity":"low","category":"correctness",
 "title":"The two mirrored ramps change their height tone at different places",
 "text":"The lower flights of both ramps climb from -24 to -16 and are mirror images in the height map (x 520 to 654 and 1394 to 1528). On the west ramp the flight has the lighter tone of the landing (#f1daa4) and turns dark (#e4cc97) only at its foot, x about 647. On the east ramp the whole flight has the dark tone, up to the passage at x 1517. H-02 wants a ramp to go from shade to shade along its length. Right: the same change at mirrored places on both. Also in: E-10, E-11, K-11, L-10, L-11."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 10/101, The Shrouded Maw

All 76 cells looked at. Five findings: one medium (decorator), three low for the cartographer and the decorator, one low for compose.

## Routes

The map has no exit, passage or name, so the walk started on its largest floors.

- Entrance hall to the west platform and arm: H-11, G-10, F-10, E-10, D-10, C-10 to C-5, D-5, E-5, F-6, G-7. Doorway, ramp and landings read as one way up. Raised: a missing tread (E-10).
- Entrance hall to the east platform and arm: I-10, J-10, K-10, L-10, M-10 to M-5, L-5, K-5, J-6, I-7. Mirror of the first; the ramp passes under the south-east passage, which the dashes show. Raised: its tone changes elsewhere than on the west ramp.
- West and east arm to the arena: G-7, I-7, H-7. Arrows and shadow show the drop.
- Antechamber to the south arm: D-11, E-11, F-11, G-11, G-10 (open frame), G-9, H-9, H-8, H-7. Reads as one way that ends at an edge. Raised: no arrow there.
- Terrace to the south-east passage: I-10, I-11, J-11, K-11, L-11, L-10. Closed by a door leaf at y 1252 and by a line at the far end. Cleared up: the 3D view shows the leaf.
- Arena to the north: H-6, H-5, H-4. The two channels end at the hall's wall. Cleared up: they are narrow raised channels, not corridors, and hang in the open beyond.
- Entrance hall to the dais: H-11, H-12. The stair is open to the north. Raised: the dais looks no higher than the hall.

## Checks

- lint: the two loose ends are the sides of the dais's stair, right.
- doors: all eight are trap panels in the arena's floor, plain floor by R-07.
- reach: seven parts, all meant; the map has no exits, and the storeys are joined by drops. I agree with the reasons.
- drops, labels, leaders, decor-check: nothing to raise.
- There is no game map to compare with.

## Unsure

- South part (antechamber, terrace, south arm): the data gives no way in on foot. I ask for the arrow because the part is drawn as in use and leads to that edge. An editor who knows the battle can settle arrow and line strength together (handoff south-parts-unreached).
- Bottom of the hall at -40: a pit is right if nobody walks there. The data has a fall to it. An editor should decide (handoff hall-bottom).
- East upper door at (1112, 1252): a wall line is right as long as the leaf never opens in the battle (handoff upper-doors).
- The storey at -24 under the arena is not visible on the map. Its outline is the arena's, so there is nothing to draw, but a player who falls through a trap panel learns nowhere that the way on goes south into the entrance hall.
""")
