import json
p='out/review-delta.json';d=json.load(open(p))
d['changes']=[
{"id":"F001","status":"fixed","why":"The arch is one light piece from cliff to cliff and down to the rock foot, with edges paler than the walls; the arena's floor goes on under it and the four old lines are gone. Its outline lies on the arch's edges seen straight down from 200 yalms. The laid-floor class on rock departs from F-01, but it only stands in for the height tone compose cannot give here, and without it the arch does not show; accepted."},
{"id":"F002","status":"fixed","why":"wall-5 is a solid wall line and meets both dashed sides at their ends."},
{"id":"F003","status":"open","why":"The title line is unchanged. It comes from zone.json, so the editors decide."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),d['new'])
r=open('out/report.md').read()
r=r.replace(r[:r.index('## Routes')],"""# Review r1 of 8/0, Boneyard Gully

The arch (F001) and the closed tunnel end (F002) are fixed. The line under the title (F003) stays open for the editors. No new finding. The 15 cells of this review were looked at; the routes through the arena and the south-east tunnel were walked again, the others kept from r0.

""")
a=r.index('- Arena (H-7) to its north end');b=r.index('- Arena (I-7) to the south-east')
r=r[:a]+"- Arena (H-7) to its north end (I-5), by H-6 and I-6: the arch reads as a light body overhead, with the floor going on under it. The terrace at H-7 can be walked up from the south.\n"+r[b:]
r=r.replace("open to the closed end. Its dashed end line raised, low.","open to the end, which a solid line now closes.")
a=r.index('- The arch:');b=r.index('- Door _081')
r=r[:a]+"- The arch: the style guide has no rule for a natural arch. It is drawn like a bridge nobody reaches, in the class for laid floor, as compose gives it no height tone. An editor may want a rule, or a way to give such a piece its height.\n"+r[b:]
open('out/report.md','w').write(r);print(r)
