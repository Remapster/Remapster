import json
def dump(p,o): json.dump(o,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
dump('out/replies.json',[
 {"id":"F004","reply":"fixed","text":"The label \"Walk of Echoes\" is there, type door, on two lines, with no arrow. It stands west of the court with a short straight leader: on the court's floor no box for two lines keeps clear of the walls and the grid line at y 960. The leader crosses both cliff lines, as no free place lies nearer. Its dot is at 1062,928, 6 px east of the listed spot, to keep off the wall. Mhaura stays without a name.","changed":["teleport-name.walk-of-echoes"]},
 {"id":"F005","reply":"fixed","text":"One small rm-one-way (0.35 of its size) crosses the ledge at 890,1185.5 and points south-east, clear of the gold house and of the quay stairs. I looked for something that stops people there and found nothing: the unseen wall ends at 896,1166, and the 3D view shows open ground down to the edge.","changed":["drop-west-terrace"]}])
p='out/handoff.json'; h=[e for e in json.load(open(p,encoding='utf-8')) if e['id']!='exits-without-name']
h+=[{"id":"walk-of-echoes-leader","for":["reviewer"],"applies_to":{"box":[924,903,1066,958]},"text":"The name Walk of Echoes stands outside the court, as its two lines do not fit inside clear of the walls and the grid line. Its leader crosses both cliff lines, which lie between the name and the teleport."},
 {"id":"mhaura-without-name","for":["reviewer"],"applies_to":{"box":[1210,1247,1242,1279]},"text":"The brief lists an exit to Mhaura at (1226,1263), set by hand and not exact. The place lies on no floor, door or boat of the map, so it has no name (E-04)."}]
dump(p,h)
p='out/report.md'; s=open(p,encoding='utf-8').read()
s=s.replace('round r0','round r1',1)
a=s.index('- Walk of Echoes (at'); b=s.index('- The leaders of the two guilds')
s=s[:a]+"- The place of the Walk of Echoes teleport is set by hand in the data and not exact, so the dot may be a few px off.\n- Mhaura has no name: the place given for it lies on no floor, door or boat.\n"+s[b:]
s=s.replace('- The leaders of the two guilds still cross','- The leaders of the two guilds and of Walk of Echoes cross').replace('between the names and the houses, and the game map does the same.','between the names and their places; for the guilds the game map does the same.')
s=s.replace('The sea, the stairs, the palms and the names are as they were.','The sea, the stairs, the palms and the other names are as they were.')
s=s.replace('## Checks',"""## Finding F004
Fixed: the teleport inside the Main Gate has its name, Walk of Echoes, small and pale. It stands west of the court with a leader, as it does not fit inside.

## Finding F005
Fixed: a small red arrow crosses the ledge south-east of the Mayor's Residence, where people can drop down but not climb back. Nothing in the data stops them there.

## Checks""",1)
open(p,'w',encoding='utf-8').write(s)
