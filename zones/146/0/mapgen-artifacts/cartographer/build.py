import re
P=[ # north side of the canyon from the exit, round the arena, back to the exit
("canyon","wall-t83920",[(869,762),(826,762),(800,755),(775,759),(754,752),(705,750),(679,769),(655,774),(632,771)]),
("canyon","wall-t5990d",[(632,771),(609,778),(605,800),(588,825),(584,850)]),
("canyon","wall-t815f9",[(584,850),(566,875),(561,900),(561,921),(571,972),(573,994),(566,1020),(566,1068),(561,1092),(561,1116)]),
("arena","wall-1",[(561,1116),(537,1138),(512,1147),(490,1168),(487,1190),(491,1234)]),
("arena","wall-ta71e4",[(491,1234),(471,1259),(471,1285),(491,1308)]),
("arena","wall-2",[(491,1308),(509,1330),(512,1383),(565,1384),(583,1402),(631,1401),(637,1391),(655,1382),(656,1357),(680,1333),(702,1331)]),
("arena","wall-3",[(702,1331),(702,1262),(725,1234),(725,1212)]),
("canyon","wall-t93c6f",[(725,1212),(725,1168),(706,1143),(680,1141),(656,1116),(656,1092),(651,1068),(652,1020),(655,996),(655,972),(640,944),(636,900),(639,874),(657,848)]),
("canyon","wall-td69c9",[(657,848),(679,841),(705,839),(755,840),(801,843),(826,847),(869,847)]),
]
f=lambda p:"M"+" L".join("%d,%d"%q for q in p)
tr={m[0]:m[1] for m in re.findall(r'id="(wall-t\w+)".*?(data-trace="[^"]*")',open('walls.svg').read())}
ring=[]
for _,_,p in P: ring+=p if not ring else p[1:]
g={"canyon":[],"arena":[]}
g["arena"].append('<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="%s Z"/>'%f(ring))
ctx=[(869,762),(894,766),(919,758),(944,741),(944,849),(896,849),(869,847)]
g["canyon"].append('<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="%s Z"/>'%f(ctx))
for a,i,p in P: g[a].append('<path id="%s" class="rm-s-wall" data-layer="walls" %s d="%s"/>'%(i,tr.get(i,''),f(p)))
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+"\n"
for a,n in (("arena","Arena"),("canyon","Canyon")): s+='<g id="%s" data-name="%s">\n%s\n</g>\n'%(a,n,"\n".join(g[a]))
open('out/drawing.svg','w').write(s+'</svg>\n')
