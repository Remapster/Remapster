import json
d=json.load(open('out/trim.json'));t=d['trims'][0]
for o in t['ops']:
    if o['op']=='notfloor' and o.get('h')==[165.5,173]:
        o['h']=[170,173]; o['why']="thin rim on the wall behind the low terrace of the west hall, 6 yalm over the terrace (166), which stays"
    if o['op']=='cut': o['why']="ceilings, vaults, beams and door heads over the corridors, halls and terraces"
json.dump(d,open('out/trim.json','w'),indent=1)
p='out/handoff.json';h=json.load(open(p))
for x in h:
    if x['id']=='west-hall-corners':
        x['id']='west-hall-terraces'
        x['text']="West hall: a ramp climbs east through the middle, from 160 to 168 yalm. On each side of it lies a low terrace, at 166 yalm in the corners (204,309) and (204,331), joined to a ledge at 168 yalm along the ramp, 1.5 to 2 yalm higher. Terraces and ledges are floor; their slanted front, from (201,307) to (207,313) and from (201,333) to (207,327), is a drop to the hall at 160. The data has more floor at 160 under the terraces: it is buried, draw none. The tops at 175 and 178 yalm near (214,309) and (214,331) are wall, no floor."
    if x['id']=='strips-west-hall':
        x['text']="The west hall has the same strips, at (195,300), (242,308) and (242,332). The two on the north side, seen in 3D, lie outside its wall; the one at (242,332) is judged by its shape and mesh. The game map draws a plain rectangle there. Close the wall across them."
    if x['id']=='no-bridges':
        x['text']="The brief lists P1, P2, P45, P46, P50 and P51 as pieces that cross the floor. None is a bridge. P1 and P2 are at 216 yalm, 26 over the hall, with nothing drawn there; P45 and P46 are tops of wall blocks in the west hall: draw none of these four. P50 and P51 are the low terraces of the west hall: draw them as plain floor with a ledge, and nothing under them. Small pieces such as P71 to P102 and P123 are tops of door heads and wall brackets: draw none."
json.dump(h,open(p,'w'),indent=1)
