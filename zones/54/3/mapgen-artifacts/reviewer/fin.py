import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map matches the game map and the data: both tunnels, the shore, the jetty and the passage to 54/9 are right, open and easy to read, and both exits are named. Only two low blemishes are left, in the way the sea fades at the two headlands nobody can reach."
d["coverage"]["G-7"]="shore and tunnel mouth right; the headland nobody reaches is paler and open at the data edge as handed off, so its loose ends are fine; a faint straight edge of the water north of it, raised"
d["coverage"]["G-9"]="shore and cliff end follow the data, the south headland paler as handed off; its line and the water beside it grow faint towards H-9, raised there"
d["new"]=[
{"role":"compose","cell":"H-9/a3","box":[954,1160,994,1178],"ids":["wall-4","water.bay"],"severity":"low","category":"design",
"title":"The coast of the south headland fades out with the water",
"text":"Along the south side of the south-west headland, from about x 956 to x 992, the sea is gone right at the land and the coast line wall-4 fades with it, until the floor ends with hardly any line. The data has water there up to x 992. wall-4 carries the mask rm-water-fade on top of its half opacity, and the fade starts at the straight end of water.bay at x 992. Right: the coast has its line to its end, at half opacity (S-04, F-03), and the water is strongest at the land and fades away from it (S-05). The decorator's handoff sea-edge explains the paler water as meant, but not the lost line. Also in: G-9."},
{"role":"compose","cell":"G-7/b1","box":[868,836,890,866],"ids":["water.bay"],"severity":"low","category":"design",
"title":"The water north of the north-west headland ends in a straight edge",
"text":"Just north of the north-west headland, from about y 845 to y 864, the faint water stops at a straight upright edge at x 886 with bare paper beside it, seen when zoomed in. It is the side of water.bay where the data has no coast; the fade has not reached zero there. Right: the water fades out softly before that edge, with no hard edge where it ends (S-05)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 54/3 (Arrapago Reef)

All 13 cells were looked at. Two findings, both low and both for compose; nothing for the surveyor, the cartographer or the decorator.

## What the checks flagged, and why it is fine

- Loose ends (lint): the four ends of wall-3, wall-t49066, wall-ta30d3 and wall-4 are where the data ends at the two headlands. Nobody can get there, and the floor stays open at the data's edge.
- Door _1i0, narrow (doors): it stands on the ship, which is left out as on the game map. The jetty's closed north end is right.
- Drops: I looked at the list and the height map and drew no finding from it. The spots beside walked floor are short, on natural slopes, at tunnel sides or at the shore. I did not go to each of them one by one in 3D.
- Reach, labels, leaders and the decor's edges: nothing to look at but the two headlands, which are meant.

## Unsure

- The two findings for compose: the decorator could perhaps also help by ending water.bay in another place, but land and the south tunnel lie close to it.
- I did not check in 3D that the ground behind the two cliff ends cannot be reached. I took it from the surveyor's handoffs; the game map leaves it out too.
- The passage to 54/9 is a closed bay on the game map. The data has a gate and a way there, so I judge the opening right.
- The two rock pillars in the south tunnel are in the data and not on the game map. I judge them right.
""")
