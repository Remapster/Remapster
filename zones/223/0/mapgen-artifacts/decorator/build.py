import re
P=open('decor.svg').read()
out={k:[] for k in('hull','main-deck','foredeck','stairs-down','cabin')}
mir=lambda p:[(2048-x,y) for x,y in p]
def d(p,close=False): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in p)+(' Z' if close else '')
def add(a,i,layer,cls,p,close=False,extra=''):
    out[a].append(f'<path id="{i}" class="{cls}" data-layer="{layer}"{extra} d="{d(p,close)}"/>')
B='rm-f-paper rm-s-building'; U=' data-unreached="1"'
def both(i,layer,cls,p,close=False,extra=''):
    add('hull',i+'-w',layer,cls,p,close,extra); add('hull',i+'-e',layer,cls,mir(p),close,extra)
# side engines: arm first, pod over it
both('engine-arm-fore-n','landmarks','rm-s-building',[(745,644),(769,655)],False,U)
both('engine-arm-fore-s','landmarks','rm-s-building',[(738,660),(760,672)],False,U)
fore=[(709,581),(741,599),(750,636),(732,668),(696,677),(663,658),(654,623),(674,590)]
both('engine-fore','landmarks',B,fore,True,U)
both('engine-fore-cap','landmarks','rm-s-decoration',[(702+(x-702)*.5,629+(y-629)*.5) for x,y in fore],True,U)
both('engine-arm-aft-n','landmarks','rm-s-building',[(719,1425),(746,1413)],False,U)
both('engine-arm-aft-s','landmarks','rm-s-building',[(724,1440),(754,1431)],False,U)
aft=[(679,1403),(714,1417),(728,1451),(714,1486),(679,1500),(645,1486),(631,1451),(645,1417)]
both('engine-aft','landmarks',B,aft,True,U)
both('engine-aft-cap','landmarks','rm-s-decoration',[(679+(x-679)*.5,1451+(y-1451)*.5) for x,y in aft],True,U)
both('side-platform','landmarks','rm-s-building',[(677,988),(620,988),(611,996),(611,1100),(620,1108),(677,1108)],False,U)
both('side-platform-arch','landmarks','rm-s-decoration',[(676,1002),(660,1012),(660,1084),(676,1094)],False,U)
# rail and ribs of the ship's side
r=[(1024,303),(948,346),(888,405),(857,468),(838,530),(826,585),(815,632),(792,680),(762,731),(725,840),(708,942),(700,1048),(708,1152),(724,1258),(753,1362)]
add('hull','rail','decorations','rm-s-decoration',r[::-1]+mir(r)[1:],False,U)
for n,p in enumerate([[(826,441),(857,468)],[(791,616),(815,632)],[(736,721),(762,731)],[(680,936),(708,942)],[(680,1154),(708,1152)],[(727,1366),(753,1362)],[(770,1464),(801,1458)],[(780,1570),(809,1560)],[(810,1684),(838,1668)],[(900,1774),(916,1746)]],1):
    both(f'rib-{n}','decorations','rm-s-decoration',p,False,U)
add('hull','rib-stern','decorations','rm-s-decoration',[(1024,1775),(1024,1807)],False,U)
w=[(1024,213),(985,256),(965,277),(933,301),(923,328),(935,336),(948,327),(960,335),(976,325),(988,304)]
add('hull','bow-carving','landmarks','rm-f-paper rm-s-decoration',w+[(1024,280)]+mir(w)[:0:-1],True,U)
# fore mast
o=[(1024,513),(999,524),(987,549),(987,690),(999,714),(1024,726)]
add('foredeck','mast-foot','landmarks','rm-s-decoration',o+mir(o)[-2:0:-1],True)
add('foredeck','mast','landmarks',B,[(1007,640),(1024,636),(1041,640),(1041,692),(1024,696),(1007,692)],True)
# engine under the stern propeller
ring=[(1024,1454),(972,1468),(932,1508),(918,1560),(932,1612),(972,1652),(1024,1666),(1076,1652),(1116,1612),(1130,1560),(1116,1508),(1076,1468)]
sc=lambda k:[(1024+(x-1024)*k,1560+(y-1560)*k) for x,y in ring]
add('cabin','engine-base','landmarks','rm-f-paper',sc(.98),True)
for n,(a,b) in enumerate(zip(sc(.98),sc(.56)),1): add('cabin',f'engine-spoke-{n}','landmarks','rm-s-decoration',[a,b])
add('cabin','engine-ring-inner','landmarks',B,sc(.56),True)
out['cabin'].append('<circle id="engine-mast" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="1024" cy="1560" r="32"/>')
# stairs
def xat(pts,y):
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        if y0<=y<=y1: return x0+(x1-x0)*(y-y0)/(y1-y0)
def tread(a,i,x0,x1,y): add(a,i,'stairs','rm-s-stair',[(x0,y),(x1,y)])
for n,y in enumerate(range(1180,1355,6),1): tread('cabin',f'stern-stair-{n}',966,1082,y)
side=[(965,869),(965,953),(987,1024)]
for n,y in enumerate(range(875,1020,6),1):
    x=round(xat(side,y))+2; tread('stairs-down',f'down-stair-{n}',x,2048-x,y)
deck=[(843,589),(829,638),(802,691),(771,738)]
mast=[(970,547),(970,691),(986,725),(1024,742)]
for n,y in enumerate(range(592,737,6),1):
    x=round(xat(deck,y))+2; m=round(xat(mast,y))-2
    tread('foredeck',f'fore-stair-w-{n}',x,m,y); tread('foredeck',f'fore-stair-e-{n}',2048-m,2048-x,y)
for k,v in out.items():
    P=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+''.join(e+'\n' for e in v),P)
open('out/decor.svg','w').write(P)
