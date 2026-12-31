import json
h=json.load(open('out/handoff.json'))
h.append({'id':'east-hall-columns','for':['reviewer','decorator','editor'],'applies_to':{'box':[1253,1061,1306,1114]},'text':'The east hall has four columns too, at about (1261, 1069), (1298, 1069), (1261, 1106) and (1298, 1106), each on a low round base inside a ring of posts about 13 px wide. They are not drawn: no remark or finding names them, and by the 3D view the column itself is only about 4 px wide, some 5 square yalms, under the 9 of W-08. If people cannot walk between the posts, the whole ring would be over it.'})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read()
r+='- Whether the four columns of the east hall, at about (1261, 1069), (1298, 1069), (1261, 1106) and (1298, 1106), should be drawn. The column is thin (about 5 square yalms, estimated from the 3D view), but each stands in a ring of posts about 13 px wide. No remark names them, so they are left out.\n'
open('out/report.md','w').write(r)
for f in('handoff','replies'): json.load(open(f'out/{f}.json'))
