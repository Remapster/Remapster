import re,json
p='out/decor.svg'; s=open(p).read()
def put(area,x):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%area,lambda m:m[1]+x,s); assert n==1
for a,n,x,y in [('north-rooms','north',1056,864),('east-rooms','east',1184,1056),('west-rooms','west',864,1056),('south-rooms','south',992,1184)]:
    d=' '.join(f'M{x+3*i},{y+3*j} L{x+10*i},{y+10*j}' for i in(-1,1) for j in(-1,1))
    put(a,f'<circle id="lift-{n}" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="10"/>\n<circle id="lift-{n}-hub" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="4"/>\n<path id="lift-{n}-arms" data-layer="landmarks" class="rm-s-decoration" d="{d}"/>\n')
for a,n,x,y in [('north-rooms','north',992,928),('east-rooms','east',1120,992),('south-rooms','south',1056,1120)]:
    put(a,f'<rect id="pit-rim-{n}" data-layer="decorations" class="rm-s-detail" x="{x-8}" y="{y-8}" width="16" height="16"/>\n')
open(p,'w').write(s)
p='out/labels.json'; j=json.load(open(p)); l=j['labels'][0]
l['label'].update(text='Beaucedine Glacier',offset=[0,140])
l['arrow'].update(gap=62,length=68)
l['note']="gamemap: printed at (791, 1474), on two lines with the grid line y=1472 between them. Moved up into row 11 so that no grid line runs through it, centred under the arrow. Spelling is the game map's; exits.json has 'Beaucidine'."
json.dump(j,open(p,'w'),indent=2)
h=[("exit-spelling",["reviewer","owner"],"The exit label reads 'Beaucedine Glacier', as the game's own map prints it. exits.json and the brief spell it 'Beaucidine'; that generated name looks like a typo at its source.",[656,1360,928,1530]),
("hall-circle",["reviewer"],"Known difference: the game's map draws the round hall as a full circle. The drawing shows the real ledges and the open shaft instead. No line is added across the passages, since it would read as a wall.",[954,954,1094,1094]),
("lift-emblems",["reviewer"],"The circle with four arms in four rooms marks a lift (@097, @098, @099, @09a). It is simplified from the emblem on the floor below each shaft, seen in 3D. The game's map does not draw it.",[838,838,1210,1210]),
("pit-rims",["reviewer"],"The small square inside each of the three square pits is the inner edge of its low rim, seen in 3D. The game's map does not draw the pits.",[966,902,1146,1146])]
json.dump([dict(id=i,text=t,applies_to={"box":b},**{"for":f}) for i,f,t,b in h],open('out/handoff.json','w'),indent=2)
open('out/notes.md','w').write("""# Map 9/3, round 1

- No notes and no findings to answer.
- Water: the brief lists none, so none is drawn.
- Lifts: a circle with four arms in each of the four lift rooms, after the emblem on the floor below.
- Pits: a thin inner square in each of the three, for the rim.
- Round hall: nothing added in the shaft.
- Exit label: moved up into row 11, off the grid line, with a shorter arrow.

## Unsure

- Spelling: the game's map prints "Beaucedine Glacier"; exits.json and the brief say "Beaucidine". The label follows the game's map.
- The game's map draws neither the lift emblems nor the pits. They are added to help the player.
""")
