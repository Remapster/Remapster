import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('giant-tree-foot','sih-gates-teleport')]
h+=[{"id":"giant-tree-foot","for":["reviewer"],"applies_to":{"box":[942,631,983,669]},
"text":"The foot of giant-tree is at (963, 667), 6 px north of the (963, 673) in F004 and ticket-2026-12-31, on purpose. At (963, 673) the lower crown of rm-tree-adoulin lies on wall-3 and hides about 22 px of it. At 667 the crown ends above the wall and the foot is still on the floor, inside the ring of the real trunk. About 10 px of wall-3 stay hidden, nearly all behind the trunk. Hiding none of it needs the foot near (949, 702), about 32 px from the real tree."},
{"id":"sih-gates-teleport","for":["reviewer"],"applies_to":{"box":[844,1608,904,1668]},
"text":"No name at the point near (874, 1638), which ticket-2026-12-31 asks about as a perhaps. The brief's table of exits marks it: people only arrive here, \"Teleport from\" Sih Gates. N-02 gives places of arrival no name. The mark was set by hand; if an editor knows that people leave from there, it needs \"Sih Gates\" as type door."}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F004","reply":"partly","changed":["giant-tree"],"text":"giant-tree is now rm-tree-adoulin in its own size. Its foot is at (963, 667), 6 px north of the point you gave: at (963, 673) this stencil hides about 22 px of wall-3, more than the old one did. Now the crown ends above the wall and the foot stands on the floor of the glade, inside the ring of the real trunk. About 10 px of wall-3 stay hidden, nearly all behind the trunk."}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
i=r.index('## The map')
r='''# Decorator, 261/0 Ceizak Battlegrounds, regeneration of 2026-12-31, r0

One shape changed: the giant tree. Everything else is as in the last run.

- F004 and ticket-2026-12-31, the giant tree (H-5): it is now `rm-tree-adoulin` in its own size, like the woods. The foot is at (963, 667), 6 px north of the point asked for. At (963, 673) the crown would hide about 22 px of the glade's north wall. Now it ends above the wall, and only about 10 px stay hidden, nearly all behind the trunk.
- ticket-2026-12-31, "Sih Gates" at the teleport (G-13): no name added. The brief marks the point as a place where people only arrive, and N-02 gives those none.
- ticket-2026-12-31, the floor: nothing of mine touches it.

`svgq.py labels` finds all 7 labels clear, and the banner covers nothing. `decor-check` lists only the two gate towers, which lie on the road's walls on purpose.

'''+r[i:]
old="- The ten single trees stay the plain `tree`, and the giant tree stays `canopy`: the ticket speaks of the woods, and the game map draws the single trees differently from the woods."
assert old in r
r=r.replace(old,'''- The giant tree cannot have its foot at the real trunk and also leave the north wall wholly free. That needs the foot near (949, 702), about 32 px away.
- The arrival mark at G-13 was set by hand. If people do leave from there, "Sih Gates" belongs beside it, small and pale.
- The ten single trees stay the plain `tree`: F004 and the ticket name only the giant tree, and the game map draws the single trees differently from the woods.''')
open('out/report.md','w').write(r)
