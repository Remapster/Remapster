import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The courtyard is now closed on its south side, as in the game, and the way south behind it steps back with paler walls. The tunnels, caves, stairs, door and passages are as clean as before. Only a blemish for compose is left: two free wall ends cut square."
d['coverage']['G-10']="unchanged, south-east side of the round chamber closed and whole"
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"wall-tcdd6d runs unbroken along y 1117 and floor-5 ends at it. The way south is floor-9 with wall-7 and wall-8 at half opacity, still open at y 1214. The short piece at 1027 to 1034, 1121 is gone, and the tunnels' lines below are still dashed. The two handoffs say so too."},
{"id":"F002","status":"open","why":"nothing changed here: the ends at 1026,1010 and 1086,1010 are still cut square at full width. It is for compose and low, so it need not hold the map up."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, map 190/2

The 7 cells of this review looked at. F001 is fixed, F002 (low, compose) stays open, nothing new.

## What I am unsure of

- **The courtyard's south wall.** It is drawn closed now, as the game's 3D data has it. Neither the cartographer nor I know of anything that opens it, but the data cannot rule out a script.
- **The passage to 190/14** (608, 960). The same kind of rock lies across it as at the two short cave ends that were left out. It is drawn open, because the brief lists it. Somebody who knows the game should say whether people get through.
- **F002.** compose may take the gap between these wall ends and the north wall for an opening, where ends keep their width. I read them as ends in the open.

## Checks

- reach: two islands, both explained by handoffs. The courtyard is reached by the stairs under its north wall; the way south cannot be reached.
- lint: the same four loose ends as before; two are F002, two are the sides of an opening.
- drops: 99 with no line, 91 in r0. The new ones are listed below.
""")
