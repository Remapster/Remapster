import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave is complete and easy to follow: every tunnel and chamber of the data is there, both one-way ledges close their way from wall to wall, and both ways out are open. One small blemish is left, at the tail of the south one-way arrow."
d['new']=[{"role":"decorator","cell":"H-8/d2","box":[1050,1004,1076,1022],"ids":["one-way-south"],"severity":"low","category":"design","title":"The tail of the south arrow pales the wall beside it","text":"The tail of one-way-south ends about 5 px below the wall wall-t538f2, so the arrow's light border lies over the wall and makes it paler between about x 1058 and x 1072. Right is a wall with its full ink there: move the arrow a few px south or turn it slightly, so that the tail lies in the middle of the way. It must still cross ledge-tc6bab from the upper east side to the lower west side, with its head clear of the walls."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 153/4, The Boyahda Tree

All 19 cells were looked at. One low finding, for the decorator; nothing sends the map back.

## Unsure

- **One-way ledges.** The heights show a drop of about 4 yalm right across both crossings. That nobody can climb back up is read from the heights, not tried in the game. The game map shows neither ledge.
- **Tunnels the game map leaves out.** The tunnel to Dragon's Aery and the eastern tunnel to the north chamber are drawn from the data alone.
- **Passage to 153/3.** Past y 1344 this map has no data, so I could not check the bend of the short way on. The cartographer calls it good to a few px.
- **Height tone.** The walked floor spans about 10 yalm, but the map has nearly one tone. That follows from the tone's minimum range and is no finding; only the ledges and arrows tell the levels apart.

## Checked and left as it is

- The drops with no line that the tool lists (3 yalm at most) are at the feet of the cave walls and along the way past the exit, where compose draws the sides. None crosses a way.
- The narrow gully in I-9 ends in rock in the 3D view, so it is rightly closed.
""")
