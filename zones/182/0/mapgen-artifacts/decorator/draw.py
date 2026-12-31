import json,re
S=json.load(open('style/stencils.json'));S=S.get('stencils',S)
if isinstance(S,list): S={s['id']:s for s in S}
g={k:[] for k in('north-terrace','half-terrace','gate','middle-arena','south-arena')}
def cut(x,poly):
    for (x0,y0),(x1,y1) in zip(poly,poly[1:]):
        if x0!=x1 and min(x0,x1)<=x<=max(x0,x1): yield y0+(y1-y0)*(x-x0)/(x1-x0)
rw=[(576,414),(573,430),(560,440),(563,454),(557,466)]
re_=[(1555,414),(1549,426),(1552,440),(1539,450),(1539,458),(1530,466)]
def flight(xs,rim,name):
    d=''
    for x in xs:
        c=list(cut(x,rim)); t=414;b=466
        if c: t=round(max(c) if name=='west' else 414); b=466 if name=='west' else round(min(c))
        if b-t>8: d+=f'M{x},{t} V{b} '
    g['north-terrace'].append(f'<path id="stairs.{name}" data-layer="stairs" class="rm-s-stair" d="{d.strip()}"/>')
flight(range(660,561,-5),rw,'west'); flight(range(1452,1552,5),re_,'east')
def half(m):
    P=[(774,1080),(774,1070),(749,1070),(749,1080),(657,1080),(657,1070),(632,1070),(632,1080),(539,1080),(539,1070),(514,1070),(514,1080),(421,1080),(421,1070),(396,1070),(396,1080),(340,1080),
     (340,1182),(396,1182),(396,1194),(421,1194),(421,1182),(514,1182),(514,1194),(539,1194),(539,1182),(632,1182),(632,1194),(657,1194),(657,1182),(749,1182),(749,1194),(774,1194),(774,1182),(867,1182),(867,1194),(892,1194),(892,1182),(984,1182),(984,1194),(1009,1194),(1009,1204),(1024,1204),(1024,1171),(1011,1171),(1011,1094),(1028,1094),(1028,1070),(984,1070),(984,1080),(892,1080),(892,1070),(867,1070),(867,1080)]
    if m:
        i=P.index((657,1080)); j=P.index((657,1182))
        # the east half ends at its fourth pier (x 1456 to 1481)
        P=P[:i]+[(657,1080),(657,1070),(632,1070),(632,1194),(657,1194)]+P[j:]
        P=[(2112-x,y) for x,y in P]
        P=[(1481 if x==1480 else 1456 if x==1455 else x,y) for x,y in P]
    return 'M'+' L'.join(f'{x},{y}' for x,y in P)+' Z'
for m,n in((0,'west'),(1,'east')):
    g['gate'].append(f'<path id="gate.{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{half(m)}"/>')
for i,(a,x,y) in enumerate([('north-terrace',1004,389),('north-terrace',1105,389),('half-terrace',1019,901),('half-terrace',1094,901),('middle-arena',1004,1309),('middle-arena',1106,1309)],1):
    g[a].append(f'<circle id="brazier-{i}" data-layer="decorations" class="rm-f-paper rm-s-detail" cx="{x}" cy="{y}" r="5"/>')
def st(a,s,x,y,k=1,mir=False):
    w,h=S[s]['size_px'];ax,ay=S[s]['anchor_px']; f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    n=sum(len(v) for v in g.values())
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if mir else ''
    g[a].append(f'<use id="plant-{n}" data-layer="decorations" href="#rm-{s}" x="{f(x-ax*k)}" y="{f(y-ay*k)}" width="{f(w*k)}" height="{f(h*k)}"{t}/>')
N,M,U='north-terrace','middle-arena','south-arena'
st(N,'bush-3',894,599);st(N,'bush-3',857,620,.93,True);st(N,'tree',890,664)
st(N,'bush-3',1258,613,1.05);st(N,'bush-3',1296,617,.95,True);st(N,'tree',1236,663,1.06,True);st(N,'bush-3',1267,668,.93)
st(M,'bush-3',1166,1297,1,True);st(M,'tree',1222,1319,1)
st(M,'bush-3',863,1350,1);st(M,'tree',866,1424,.97,True)
st(U,'tree',1118,1824,1);st(U,'bush-3',1066,1835,.95);st(U,'bush-3',1181,1774,.93,True);st(U,'bush-3',1165,1818,1.05)
t=open('decor.svg').read()
for k,v in g.items(): t=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+''.join(l+'\n' for l in v),t)
open('out/decor.svg','w').write(t)
json.dump({"units":"px","labels":[{"id":"teleport.xarcabard-s","type":"door","anchor":{"map":[1056,556]},"label":{"text":"Xarcabard [S]","offset":[0,42],"align":"center"},"note":"brief: exits, the conflux at (1056, 556) leads to Xarcabard [S] (137); a teleport to another zone has its name beside it (N-02)"}]},open('out/labels.json','w'),indent=1)
json.dump([
{"id":"ramps","for":["reviewer"],"text":"The bridge to the south arena (y 1504 to 1600) and the north walkway (y 318 to 370) climb, but their texture and the 3D view show smooth paving with no treads. They are ramps and have no stair lines (F-08), against the cartographer's note on the bridge. The west and east flights have treads and are drawn.","applies_to":{"box":[1008,318,1104,1618]}},
{"id":"gate-building","for":["reviewer"],"text":"The gate building is drawn as a landmark on purpose: two halves with paper inside, its walls at y 1080 and y 1182 with their piers, traced from the texture map from x 340 to x 1481. Its west part really runs farther than its east part. Nobody walks inside but in the passage. The lines across the way south of it are the drawbridge, not a barrier and not stairs.","applies_to":{"box":[338,1068,1483,1293]}},
{"id":"plants","for":["reviewer"],"text":"The trees and bushes stand where the 3D view shows real ones, on the earth patches at the broken rims (L-09). They are not on the texture map, as the trim takes them away. The six small circles are braziers.","applies_to":{"box":[828,380,1300,1850]}},
{"id":"conflux-names","for":["reviewer"],"text":"Only the conflux at (1056, 556) has a name, as it alone leads to another zone. The 15 others lead into this zone and have none (N-02). No area has a name in the data, and there is no game map, so none is given."}
],open('out/handoff.json','w'),indent=1)
