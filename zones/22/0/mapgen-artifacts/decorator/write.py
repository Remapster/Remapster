import json
h=json.load(open('out/handoff.json'))
new=[]
for e in h:
    if e['id']=='rock-fills':
        e['text']="By feedback no-rock-symbols the six larger rocks of the southeastern ground keep their light fill, just inside their outline. The ten smaller rocks the cartographer drew this round (wall-23 to wall-32) have bare paper inside, as W-08 asks, and no fill from me. So the map has rocks with and without fill; an editor may want one way for all. Where decor-check lists rock-fill-tbe3cd or rock-fill-t4d857 as a fill on a wall, it is meant."
    if e['id']=='spire-label':
        e['text']="By feedback spire-no-exit-arrow the exit z0m0 has its label but no arrow and no leader. The label stands left of the Spire's ground and names both the exit and the tower. That it is 158 px from the exit is meant."
    new.append(e)
new.append({"id":"grid-pieces","for":["reviewer"],"applies_to":{"box":[249,508,1804,1504]},"text":"The 41 grid pieces (grid-1 to grid-41, in the order of feedback grid-signs-at-edges) are turned and mirrored because that remark asks for it. grid-41 in K-6 lies in the brown opening: this is meant. They stand for nothing in the data."})
json.dump(new,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F001","reply":"partly","text":"The six rock stencils rock-13 to rock-18 are gone, and I put nothing in their place; the conifers stay. The six larger rocks keep outline and light fill, as feedback no-rock-symbols asks. One difference is left: this round the cartographer drew ten smaller rocks (wall-23 to wall-32) as outlines with bare paper inside, by W-08, three of them where rock-15, rock-17 and rock-18 stood. So some outlined rocks have a fill and some have none. I did not change this, because the remark says that the six fills stay; an editor can decide on one way.","changed":["rock-13","rock-14","rock-15","rock-16","rock-17","rock-18"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 22/0, round r0

## Remarks
- **no-rock-symbols**: done. rock-13 to rock-18 are out, with nothing in their place. The six filled rocks and the conifers stay.
- **spire-tower-from-front**: done. The Spire from above is out; the stencil `spire` stands at px (800, 1213), its foot at y 1253, in its own size of 71 by 85 px. It touches no wall, and floor is free all round it.
- **spire-no-exit-arrow**: done. The exit keeps its entry and its name, without arrow or leader. The name has not moved.
- **grid-signs-at-edges**: done. All 41 pieces stand at the places given, with the stencil, width, turn and mirroring given. None had to move. None touches a gate, a name or another piece.

## Findings
- **F001**: partly. The six stencils are out. See the first point below.

## Unsure
- Rocks still come in two kinds. Six have a light fill, which the remark keeps. The cartographer's ten new, smaller ones have bare paper inside, as W-08 asks. In L-10 and M-10 both kinds stand near each other. Taking out the six fills, or filling the ten, would make them alike; that is for an editor to decide.
- Three of the new outlines stand where rock-15, rock-17 and rock-18 were. The remark says to put nothing there, but it speaks of the symbols, and the outlines are the cartographer's.
- The kiosks and conifers are not on the game map. They are unchanged from the last run.

## Checks
The labels are clear. decor-check lists two rock fills that touch their own outline (rock-fill-tbe3cd, rock-fill-t4d857), as before; this is meant. I looked at the preview of every part of the map.
""")
