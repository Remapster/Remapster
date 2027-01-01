import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='decor-empty':
        e['id']='decor-only-pond'
        e['text']="decor.svg holds only the pond at I-8, and labels.json is empty, on purpose. The game map draws only the outline of the cave and the rock pillar, and prints no name but the title. The map has no exits, so there are no exit labels."
    if e['id']=='no-water':
        e['id']='pond-i8-filled'
        e['applies_to']={'box':[1096,1040,1124,1080]}
        e['text']="ticket-2026-12-31 holds here: the brief's table Hollows with water lists I-8 as deep. The hollow north-east of the pillar is filled as a pond (W-12), though the 3D view and the game map show bare ground. It reaches from the cave wall to the pillar on purpose: its two shores are light lines, and the way round the pillar leads through it with no wall across. The brief's other hollow with water, at (1120, 1049), lies in the cleft behind the cave wall, which the cartographer left out (holes-closed), so no water is drawn there."
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
