import re
m=lambda pts:[(2048-x,y) for x,y in pts]
P=lambda pts,z=False:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
out={k:[] for k in('north-chamber','north-corridor','great-hall','entrance-corridor')}
def w(a,i,pts,layer='walls',z=False,extra=''):
    d=pts if isinstance(pts,str) else P(pts,z)
    out[a].append(f'<path id="{i}" class="rm-s-wall_built" data-layer="{layer}"{extra} d="{d}"/>')
def f(a,i,d,layer): out[a].insert(0,f'<path id="{i}" class="rm-f-floor_built" data-layer="{layer}" d="{d}"/>')
c='north-chamber'
# left half; the right half is its mirror about x=1024
SW=[(956,539),(980,525),(990,540),(1006,552)]
Wst=[(956,460),(933,500),(950,529),(973,515),(965,500),(980,474)]
NW=[(962,449),(985,409),(1018,409),(1018,437),(1001,437),(986,463)]
pl=[(1006,552),(990,540),(980,525),(973,515),(965,500),(980,474),(986,463),(1001,437)]
for k,(q,s) in enumerate(((lambda p:p,'w'),(m,'e'))):
    w(c,f'wall-chamber-s{s}',q([(980,525),(956,539),(971,566),(987,566)]))
    w(c,f'wall-chamber-{s}',q([(980,474),(956,460),(933,500),(950,529),(973,515)]))
    w(c,f'wall-chamber-n{s}',q([(986,463),(962,449),(985,409),(1018,409),(1018,437)]))
    w(c,f'wall-rail-{s}',q([(1006,552),(1006,608)]))
    f(c,f'floor-ledge-{s}',P(q(Wst),1),'floor-L0'); f(c,f'floor-ledge-n{s}',P(q(NW),1),'floor-L0')
ring='A31,31 0 1 0 1006,516'
w(c,'wall-pit',P(pl+m(pl)[::-1])+' L1042,516 '+ring+' Z',extra=' data-pit="1"')
w(c,'wall-pit-under-ramp',[(1006,552),(1042,552)],'walls-hidden')
f(c,'floor-ring','M1006,568 L1042,568 L1042,516 '+ring+' Z','floor-L1')
w('north-corridor','wall-tce7a1',[(987,566),(987,686)]); w('north-corridor','wall-t59b29',[(1061,566),(1061,686)])
g='great-hall'
w(g,'wall-t2ff15',[(1012,686),(912,686),(912,956),(833,956),(833,1052)])
w(g,'wall-tdb2c7',m([(1012,686),(912,686),(912,956),(833,956),(833,1052)]))
w(g,'wall-ta0ae5',[(833,1052),(912,1052),(912,1322),(1012,1322)])
w(g,'wall-t133bc',m([(833,1052),(912,1052),(912,1322),(1012,1322)]))
pn=[(981,686),(981,696),(992,711),(1006,711),(1006,698),(1012,692),(1012,686)]
ps=[(1012,1322),(1012,1318),(1006,1312),(1006,1306),(998,1306),(992,1312),(992,1322)]
w(g,'wall-tbe41f',pn);w(g,'wall-t1d901',m(pn));w(g,'wall-pier-sw',ps);w(g,'wall-pier-se',m(ps))
E=1360
w('entrance-corridor','wall-tfe541',[(992,1322),(992,E)]);w('entrance-corridor','wall-t3e241',[(1056,1322),(1056,E)])
L=[(1006,552),(990,540),(980,525),(956,539),(971,566),(987,566),(987,686),(1012,686)]+pn[:-1][::-1]+[(912,686),(912,956),(833,956),(833,1052),(912,1052),(912,1322)]+ps[::-1]+[(992,1322),(992,E)]
f(g,'floor-main',P(L+m(L)[::-1],1),'floor-L0')
f('entrance-corridor','floor-exit',P([(992,E),(1056,E),(1056,E+64),(992,E+64)],1),'context')
s=open('drawing.svg').read()
b=''.join(f'<g id="{k}" data-name="{k.replace("-"," ").title()}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in out.items())
open('out/drawing.svg','w').write(s.replace('</svg>',b+'</svg>'))
s=open('out/drawing.svg').read();n={'wall':0,'floor':0};names={}
def r(x):
    i=x[1]
    if re.match(r'wall-t[0-9a-f]{5}$',i): return x[0]
    k=i.split('-')[0]; n[k]+=1; names[i]=f'{k}-{n[k]}'; return f' id="{names[i]}"'
s=re.sub(r' id="((?:wall|floor)-[^"]+)"',r,s); open('out/drawing.svg','w').write(s); print(names)
