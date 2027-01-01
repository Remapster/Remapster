import json
R=json.load(open('scratch/ponds.json'))
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='damp-hollows']
for e in h:
    if e['id']=='ponds':
        e['text']=e['text'].replace('The shores have new points this round (F003), between the same ends, up to 2 px off the old ones. Decorator: move the shore side of the ponds and their edges onto these points, so that no gap or overlap stays.','Their shores are unchanged this round and have these points (F003); the ponds and their edges follow them.')
        assert 'unchanged this round' in e['text']
T={
'pond-cavern-north':'in the big cavern, people walk round it; the notch in its south side is a rock',
'pond-cavern-south':'in the big cavern, people walk round it',
'pond-north-tunnel':'across the tunnel to 86/9',
'pond-southwest-tunnel':'across the tunnel to the south-west part',
'pond-east-tunnel':'across the tunnel to 86/11 in the east',
'pond-far-east-tunnel':'across the same tunnel, nearer the passage'}
for k,v in R.items():
    x=[p[0] for p in v];y=[p[1] for p in v]
    h.append({'id':k,'for':['decorator','reviewer'],'applies_to':{'box':[min(x)-2,min(y)-2,max(x)+2,max(y)+2]},
    'text':f"New pond (ticket-2026-12-31, W-12), {T[k]}. The floor is cut out here on purpose. Decorator: fill it with rm-f-pond, on these points, closed: "+' '.join('(%d,%d)'%tuple(p) for p in v)+". Give the shore a thin, light edge as on the three side caves, and no dark line: the way over the water is open."+(' Its two long sides lie on the tunnel walls, which run on beside it; only the two shores across the tunnel need an edge.' if 'tunnel' in k else '')})
h.append({'id':'tunnel-between-ponds','for':['decorator','reviewer'],'meant':True,'applies_to':{'box':[1288,920,1332,990]},
 'text':'floor-7 is the stretch of the east tunnel between two ponds, so the floor pieces do not touch. It is no island: people go on through the water on both sides. floor-6, floor-8 and floor-9 are cut off from floor-1 by a pond in the same way.'})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: 86/15 Everbloom Hollow, regeneration run, round r0

**ticket-2026-12-31, carried out.** The brief's table "Hollows with water" lists all six places, each as deep water, and no ice or snow lies over them: the texture shows dark sand with plants. They are ponds now. I cut the floor out of them along the edge that the floor data and the texture share.
- (992, 976) and (1012, 1000) lie in the big cavern. People walk round them.
- (1000, 856), (940, 1128), (1304, 936) and (1320, 980) lie across tunnels, from wall to wall. The tunnel walls run on beside the water and no line goes across, so the ways stay open.

The floor is five pieces now, as the ponds in the tunnels part it (`floor-1`, `floor-6` to `floor-9`). Seven walls have an extra point where a shore meets them, which moves them by 0.3 px at most. Nothing else changed.

**Waits for the decorator.** The six ponds have no colour yet; until then they show as bare paper. Their points are in the handoff.

**Changed on purpose**
- I drew no wall line round the two ponds in the cavern, though W-12 asks the cartographer for a closed one. The remark wants the way over them open, and the three side caves have their thin edge from the decorator too.
- The rows of the table at (1014, 845), (1332, 969), (928, 1113) and (944, 1139) are the burrows beside the four ponds in the tunnels. They stay left out (W-07).

**Kept from the earlier runs**
- The three side caves are ponds (F001), with soft shores (F003) and pale walls round the two large ones (F004).
- The narrow burrows are left out. The south-west tunnel is floor with walls, not a room. The boulder has three ledges and is open at its ramps.
- Drops still listed by `finish` are steps in the sandy ramps, feet of the rock walls and burrows, and the rims of the new ponds. They have no line.

**Unsure**
- Whether people can wade through the four ponds in the tunnels. The floor data calls them deep water and has no floor in them, and they are the only way to three of the four passages: 86/9, 86/11 in the east and 86/14. I drew them open, as the remark says. A look in the game would settle it.
- The four passages: in the 3D views a rock face closes each, and the game map closes the ends too. They are open here because the brief lists them.
- Whether the boulder's ledges are wanted, as the game map does not draw it.
''')
