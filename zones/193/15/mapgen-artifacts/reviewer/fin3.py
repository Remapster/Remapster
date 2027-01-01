import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ten free rock columns of ten-free-columns now have closed outlines at the right places, and the room with the Strange Apparatus is drawn whole and named, as its two remarks ask. All tunnels, halls, the six passages and the exit are open and joined. F003 is fixed and there is no new finding."
d['remarks']={k:"followed" for k in ("cartographer:strange-apparatus-room","cartographer:ten-free-columns","decorator:strange-apparatus")}
d['new']=[]
d['changes']=[{"id":"F003","status":"fixed","why":"Each of the ten spots has a closed outline with bare paper inside, wall-23 to wall-32, at the place and about in the shape of the height map. None touches a wall, and the 19 older columns are still there."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
routes=r[r.index('## Routes'):r.index('## Looked at and left')]
routes=routes.replace("The short southern end is closed by rock.","The short southern end is closed by rock.\n- West hall to the Strange Apparatus: F-11, F-12, E-12. Open from the hall through the dashed tunnel, the small hall and the plain door into the round chamber. Nothing leads on from there.")
routes=routes.replace("193/14 at (704, 1504) into","193/14 at (704, 1504), now drawn on as the way from the apparatus room, into")
open('out/report.md','w').write("""# Review r0 of 193/15, Ordelle's Caves (regeneration ticket of 2027-01-01)

All 42 cells were looked at. The ten columns of ten-free-columns are drawn, wall-23 to wall-32: each is closed, has bare paper inside, stands clear of the walls and lies where the height map shows it. The 19 older columns are still there. The room with the Strange Apparatus is whole and named, with the stencil's anchor at (607, 1513). F003 is fixed. No new finding.

## Unsure

- **East arrow and wall-30 (I-11).** About 1 px lies between the head of the red arrow and the outline of wall-30 at (1101, 1355), and the arrow's light border reaches that line. E-09 asks for about 2 px. Both can be read, and ten-free-columns says that the arrows stay, so I raised nothing. If an editor wants more room, about 4 px to the west is enough.

"""+routes+"""## Looked at and left

- The drops check lists 20 spots with no line, all 1.3 yalm or less. I did not measure them one by one; in the pictures I saw none across a way.
- A few thinner rocks, about 6 px across on the height map, have no outline, for example near (795, 1299) and (855, 1361). They are under the size of W-08.
- C-13 and C-14 are empty because the game map has only its compass there, and I-14 because it has only its title banner there. The data has no floor in them.
- The side chamber of the middle hall lies apart from the way next to it in the data, so the crossing lines of the game map are rightly not drawn.
- The floor south of the ledge in the west hall, which the data calls doubtful, is reached by the west tunnel (F001), so its lines are rightly not paler.
""")
