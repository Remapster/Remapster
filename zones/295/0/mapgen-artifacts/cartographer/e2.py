import re,json
p='out/drawing.svg'; t=open(p).read()
for i in('wall-t42fb9','wall-t42ea0'):
    t,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',t); assert n==1
for a,b in((' L1478,998 L1478,1039"',' L1478,998 L1478,1126"'),(' L1478,1126 L1478,1085"',' L1478,1126"')):
    assert t.count(a)==1; t=t.replace(a,b)
open(p,'w').write(t)
h=json.load(open('out/handoff.json'))
h.append({"id":"crates","for":["reviewer"],"text":"The drops that svgq finish still lists have no line on purpose. The tall ones looked at in 3D are stacks of crates and barrels (E-9, F-8, G-9); the others are small spots or lie beside a drawn line, at places the brief's table does not name, so they stay as in the original."})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Report, 295/0, round r0

No remarks and no findings to answer. The drawing is the original's (234/0); only what the event closes was changed.

## Changed
- North gate (F-4): tunnel floor taken out. The floor ends at the unseen wall, y 579, with a wall across.
- West way of the yard (D-7): tunnel floor taken out, the rock wall goes on across the mouth.
- South gate (H-10): tunnel floor taken out. The floor ends at the unseen wall, y 1259, with a wall across.
- Residential Area (L-8): the floors behind the three doors taken out, the east wall is one line. wall-t42fb9 and wall-t42ea0 are now part of wall-t97461.

## Left as it was, on purpose
- Places 1 to 6 and 9 to 12 of the table: only rooms behind the street fronts are gone, which were not drawn. The new ground is roof eaves and canopies.
- Places 7, 8 and 13, the Chocobo Stables: rooms and a small fence gone, the yard's wall is the same.
- Place 14: water behind the doors of the Residential Area, never drawn.
- Drops that the check lists: the tall ones looked at in 3D are crates and barrels.

## Unsure
- South Auction House (H-8): the data calls the terrace out of reach from the foot of its stairs. The heights and the 3D view show open stairs, and no unseen wall is listed, so they stay open. Only a try in the game settles it.
- The gates are closed at the unseen walls. In 3D the tunnels behind them still look open.
''')
