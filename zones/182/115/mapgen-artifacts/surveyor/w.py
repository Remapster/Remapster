import json
p='out/trim.json';d=json.load(open(p));o=d['trims'][0]['ops']
o[0]['why']="floating islands and the beams between them, 50 to 90 yalms over the hall at H-11, the walkway at H-9 and the edge of the hall at F-11"
o[1]['why']="trees and creepers over the south-west side of the round hall at E-6"
o[2]['why']="trees, bushes and creepers over the hall at I-8, at H-8 and I-9 too"
o[3]['why']="corner of the hall at K-6 with its underside and bush, which nobody reaches and which hangs 18 yalms over the south-east side of the round hall at J-5"
json.dump(d,open(p,'w'),indent=1)
h=[
("cut-corner",["cartographer","reviewer"],"The trim cuts the north-west corner off the hall at K-6, because it hangs 18 yalms over floor people walk on in the round hall at J-5. The ragged edge there, about (313,188) to (328,178) in map units, is my cut and no broken floor. In the game the hall's paving goes on over the rim of the round hall. The rim itself is shown whole. To see the corner uncut: mg extract view with --trim none.",[313,177,328,190]),
("removed-shapes",["reviewer","cartographer"],"Removed, as they hide floor people walk on: three floating islands with the beams between them at G-11, H-11 and G-12, and one island at H-9, all 50 to 90 yalms up; trees, bushes and creepers at E-6 and in the hall at I-8. There is no game map to compare with.",[160,165,295,385]),
("unreached-halls",["cartographer","reviewer"],"Five halls are in the picture but the floor data gives no way to them: H-5, K-6, E-8, F-11 and J-10, with their broken walkways and the loose piece at G-13. They are built like the walked halls and lie at other heights. Their floor is not in walkable.geojson. I left them in; if they are drawn, F-03 asks for paler lines, while T-06 says nothing is invented round an arena. That choice is open.",[115,140,365,415]),
("floating-islands",["cartographer","decorator","reviewer"],"The mossy islands and single rocks round the ruins (the large one with towers at D-12 to F-14, the one at H-15, those at E-4 to F-4, the small rocks) float in the air and nobody walks there: scenery, no floor. They hide no walked floor, so the trim leaves them in; their wall lines are of no use.",[95,115,360,510]),
("island-below",["cartographer"],"The green ground with stepped lines at F-8 and G-8, on the west and north of the round hall, is an island about 40 yalms below it. Its wall lines (the nested angles at (185,253), the line from (205,235) to (232,252)) are not walls of the hall. The hall's own edge is its curved parapet.",[178,232,234,272]),
("parapets",["cartographer"],"The halls and walkways hang in the air with a low parapet of about 1 yalm along the edge, then a deep fall. The two faces in the brief (F-9 and H-8) are such parapets: the wall runs along the inner side, as on the other sides, and the floor data beyond it is only the parapet's top. Some traced lines jump between the parapet and the ragged outer rock; take one of them all along.",[190,240,262,290]),
("broken-edges",["cartographer"],"No parapet stands where the hall has broken away: south-west side of the round hall at E-6, south-east corner of the hall at I-9. The floor ends there at a fall, on pale bare earth, which is walked floor. The preview has little or no line at I-9; the edge needs one.",[158,168,298,288]),
("broken-ends",["cartographer","decorator"],"Four walkways end broken off in the air: H-7 (north), K-5 (east), I-12 (east), G-13 (south). No exit or passage is known there, so the way ends with a line (E-01). Stairs lie on the long walkways and at the broken ends at H-7, K-5 and G-13.",[222,145,356,408]),
("no-exit-opening",["cartographer","decorator"],"The one exit in the brief, at (986,1499) px in the hall at H-12, is a Veridical Conflux standing on the floor, set by hand: no opening in the wall belongs to it.",[240,368,253,381]),
("pillars",["cartographer"],"The small squares in the middle of the halls at H-11 (244,360) and I-8 (275,264) are single pillars. Pairs of pillars with an arch stand at each mouth between a hall and a walkway: the way through is open.",[240,240,300,385]),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to={"box":b}) for i,f,t,b in h],open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w')) if 0 else None
open('out/report.md','w').write("""# Survey of 182/115, Walk of Echoes, r0

There were no feedback, findings or earlier trims, and this map has no game map.

## The trim

One trim, `ruins`. All walkable floor is one piece on level 0, and none of it lies over other walkable floor: halls and walkways that go down from 0 yalms at F-5 to -72 yalms at J-5. The cover passes with 99.9 % visible; what is left is thin strips under arches and the like.

| removed | why |
|---|---|
| floating islands and beams at G-11, H-11, G-12, H-9 | 50 to 90 yalms up, over the hall at H-11, a walkway and the edge of the hall at F-11 |
| trees and creepers at E-6 | they hid the broken side of the round hall |
| trees, bushes and creepers in the hall at I-8 | they hid its floor and broken corner |
| the north-west corner of the hall at K-6 | nobody reaches it, and it hid the floor and rim of the round hall at J-5, 18 yalms below |

The tracing settings are the defaults.

"Floor no picture shows" lists five patches. Nobody reaches them and nothing is drawn there: they are flat sheets in the data below the halls, not floor to show.

## Unsure

- **Five halls nobody reaches** (H-5, K-6, E-8, F-11, J-10). I kept them in the picture. Whether the map draws them pale (F-03) or leaves them out (T-06) is for the later roles or an editor. The data has no way to them; whether the game carries players there in some battles I cannot tell from it.
- **The cut corner at K-6** has a ragged edge in the picture. If that hall is drawn, its corner has to be completed by hand.
- **The scenery islands** stay in, as they hide nothing. They give stray lines, most of all the one below the hall at G-8.
""")
