import json
t=("Nothing is changed; the reviewer decides. The 0 % is right, I measured it too, but this land is not the floor of 30/1. In the 3D, mg view at (1100, 1100) looking straight down shows it with --of 2 and nothing at all there with --of 1. 30/1 has a land of nearly the same shape of its own, farther north in the zone; --of zone from high above shows the two side by side. So Z-02 does not apply: no floor is on both maps. "
"The missing floor is what the surveyor calls a data gap in the brief (central-land-no-floor-data): 'Do not leave it out and do not draw it as unreached'. The brief also puts home point 1 at (1110, 1183), on floor-5, among the points the drawn floor must hold, and the game map fills these five pieces like the islands. "
"What I cannot rule out: that this land is scenery nobody gets to, and home point 1 belongs on the land of 30/1. The surveyor can settle it: is the floor missing in the game's own data here, and on which land does home point 1 stand? If it is scenery, I make the change just as F007 asks and set the tone again.")
json.dump([{"id":"F007","reply":"refused","text":t,"changed":[]}],open('out/replies.json','w'),indent=1)
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('knoll-in-walls','central-land-is-of-this-map')]
h.append({"id":"central-land-is-of-this-map","for":["surveyor","reviewer"],"text":"F007 takes the central land for that of 30/1. The 3D of 30/1 has nothing here; its own land of nearly the same shape lies farther north in the zone. To settle: does the game's data really have no floor on this land, and does home point 1 at (1110, 1183) stand here or on the land of 30/1? If nobody gets here, floor-1 to floor-5 go and the walls turn pale.","applies_to":{"box":[776,846,1492,1272]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read().split('\n## Round r3')[0].rstrip()
open('out/report.md','w').write(r+'''

## Round r3
- F007: refused, the drawing is unchanged. The finding takes the central land for floor of 30/1. The 3D shows that it belongs to 30/2; 30/1 has a land of nearly the same shape farther north. The brief calls the missing floor a data gap and puts home point 1 on this land.
- Still open: whether people get to this land at all. The surveyor can settle it with the game's floor data and the place of home point 1. If they do not, the change F007 asks for is right.
- The handoff on the knoll at G-9 is gone, as the decorator has done it.
''')
