import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='southwest-pit-checked']
h.append({"id":"southwest-pool-back","for":["reviewer"],"applies_to":{"box":[985,1428,1010,1452]},
"text":"The pool at the west end of the southwest tunnel is drawn again, water.pool and water.pool-edge, by the remark southwest-pool-is-water: it was seen in the game, filled with water. This replaces southwest-pit-checked and overrules F004. The brief's water list lacks this pool, and the texture shows only a dark hollow there. The thin edge toward the tunnel is meant: the wall is open there."})
open(p,'w').write(json.dumps(h,indent=2)+'\n')
p='out/report.md'; r=open(p).read()
i=r.index('## This run'); j=r.index('## On the map')
r='''# Zeruhn Mines, map 172/0, decorator, r0

A run for a regeneration ticket. One remark for the decorator, no findings.

## This run
- southwest-pool-is-water: done. The pool at the west end of the southwest tunnel (H-11) is back, with its thin edge toward the tunnel, with the points, classes and drawing layers the remark gives. It meets the cartographer's wall round it, and the floor ends at its edge. This undoes the last run's removal, which was wrong.
- The canal and `labels.json` are unchanged. The checks of decor, labels and leaders report nothing.

'''+r[j:]
k=r.index('- The southwest hollow:'); e=r.index('\n',k)+1
r=r[:k]+r[e:]
r=r.replace('The canal has no name in the files here, so it has no label.','The canal and the pool have no name in the files here, so they have no label.')
r=r.replace('\n## Left out','- The southwest pool, in the pond colour, as the game map tints it green.\n\n## Left out',1).replace('\n\n- The southwest pool,','\n- The southwest pool,')
open(p,'w').write(r)
