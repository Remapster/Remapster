import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is sound: every way is open, the exits read clearly, and no water is left. The canal bed runs on as plain floor under the three small bridges, and the two sunk canal ends are plain floor too. Only three low blemishes for compose are still there."
d['remarks']={"cartographer:canal-is-dry":"followed: floor lies again under and beside the three small bridges, in the tone of the bed, with no shore lines; the two sunk ends are plain floor behind their ledge","decorator:canal-is-dry":"followed: no pond and no water edge is left in decor.svg or on the map"}
d['changes']=[
{"id":"F008","status":"open","why":"no change in G-7: the inner corner past z4p4 still slants from x 852 to the corner at (858,934)"},
{"id":"F010","status":"open","why":"no change: the outer side of floor-20 is pale from its corner (870,922) on, the inner side is at full strength up to about x 852"},
{"id":"F016","status":"open","why":"no change: at zoom 3 the edge pixel is 80,46,17 at y 648 against 152,121,74 at y 640 and 656; in F-8 it is 91,58,24 at y 1018 against 152,121,74 at y 1024"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
routes=r[r.index('## Routes'):r.index('## Unsure')]
old=[l for l in routes.splitlines() if 'small bridges' in l][0]
routes=routes.replace(old,"- Along the bed under the three small bridges: H-6, I-7, I-8. Open; the bed is plain floor on both sides of each bridge, and the two lines across are the bridge's edges.").replace("Raised: thick spots on its walls.","The thick spots on its walls are F016.")
open('out/report.md','w').write("""# Review r0 of map 169/1, regeneration ticket for canal-is-dry

Both remarks canal-is-dry are followed: the five ponds and their shores are gone, and plain floor lies in their place. The earlier remarks on the exits in F-5 and F-6 still hold. Nothing new is raised. F008, F010 and F016 are still there, all low and for compose.

"""+routes+"""## Unsure

- START.md says there are no open findings, but findings.json has F008, F010 and F016 open. I looked at all three and gave each its word.
- The sunk end at (1114,1120) is a little lighter than the bed beside it (231,205,150 against 221,193,138), though it lies about 2 yalms lower. The one at (922,736) is almost the same as the bed. Only about 3 px of each show between the lines, so I did not raise it.
- That the canal is dry rests on the editors' remark. The floor data still says water, and I cannot check the game.
- The grid line y 832 runs between the two lines of the northern Full Moon Fountain. It touches no letter and the decorator's reason is good, so it is no finding. An editor may read N-05 more strictly.
- That people can only drop in at z4p6 is judged from the heights, not tried in the game.
- I see map 169/1 only, so I did not compare the look with 169/2.
""")
