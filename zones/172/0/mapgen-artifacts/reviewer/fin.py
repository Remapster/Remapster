import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean and readable: every way, chamber, dead end and exit of the game map is at its true place. The hole in the southwest is a pool again, exactly as both remarks ask, and the pit is gone. One low finding stays open for compose, the blunt ends of the canal's four bank lines."
d['remarks']={"cartographer:southwest-pool-is-water":"followed","decorator:southwest-pool-is-water":"followed"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Looked at zoom 8 at both ends: at y 512 and y 1152 the four lighter bank lines still stop at full width with a round cap while the water fades. The outer walls taper."},
{"id":"F004","status":"withdrawn","why":"I was wrong: the hole was seen in the game, filled with water from wall to wall (remark southwest-pool-is-water). It is drawn as a pond again, which is right; it must not go back to a pit."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Zeruhn Mines (172/0), regeneration run for the pool

All 22 cells looked at. The remark southwest-pool-is-water is followed by both roles: the wall, the water and its thin edge have the very paths the remark gives, and wall-11 and the pit mark are gone. F004, which had asked for the pit, is withdrawn. The earlier remarks canal-bank-ledges and small-loop-rocks-closed still hold. No new finding. F001 (`low`, `compose`) stays open: the four bank lines of the canal end blunt. Nothing goes back to a role.

## Routes

- Bastok Mines to Korroloka Tunnel: I-7, H-7, over the bridge, G-7, F-7, E-7. Open all the way; the ledges at the bridge do not look like walls across it.
- Crossroads to the water work and the four cells: H-7, H-6, I-6. Open; the closed strip south of the platform is its parapet.
- Crossroads to the great chamber: H-7, H-8, I-8, with the dead end in I-8. Open. The three shelves in the chamber are closed off and read as rock.
- Great chamber to the round chamber in the northeast: I-8, J-8, J-9. Open, ends closed.
- Great chamber to the eastern tunnels: I-9, I-10, J-10, J-9, K-9, K-10. Open, every dead end closed.
- Great chamber to the southwest pool: H-9, H-10, I-10, I-11, H-11. Open by the east side of the small loop; the west side ends closed twice, as the editors asked. The way ends at the pool, which reads as water. The data stops people along the line of its edge (stops.geojson), so nobody walks on into it.

## Unsure

- **The pool in the data**: the brief's list of water still lacks it. Only the remark and the game map say it is water, so a later run could take it for a dry hollow again.
- **The shelves**: that nobody can get up comes from the data; nobody has tried it in the game. The game map draws no line there. A mining point is listed at (1134, 1193), on the wall behind the south shelf; I do not know from where people use it.
- **Canal banks**: if somebody finds in the game that people cannot drop onto them, F-03 asks for paler lines there.
- **29 drops without a line** in the list of `svgq.py finish`: each is at most 3 yalm long. By their places I read them as crates in the hall, sheds, rubble and short rock steps. I did not look at each one up close.
- **`walls.svg`** is named in the skill but was not in the folder.
""")
