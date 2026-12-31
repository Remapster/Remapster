import re
m=lambda P:[(x,2048-y) for x,y in P]
d=lambda P,z=False:"M"+" L".join(f"{x},{y}" for x,y in P)+(" Z" if z else "")
area=lambda P:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))
hallN=[(537,1020),(533,1015),(527,1014),(531,993),(539,973),(552,973),(555,960),(551,955),(567,940),(578,944),(586,934),(584,928),(604,920),(625,916),(627,922),(633,926),(639,926),(644,922),(645,913),(661,908),(674,911),(682,908),(687,896),(682,892),(694,876),(712,870),(735,858),(753,852),(756,859),(760,862),(767,862),(771,859),(774,852),(791,858),(815,870),(832,876),(845,892),(840,897),(840,903),(847,909),(865,908),(881,913),(884,922),(889,926),(895,926),(900,922),(901,916),(922,920),(942,928),(940,934),(942,940),(948,944),(955,944),(960,939),(974,944),(971,949),(972,956),(978,961),(984,961),(989,957),(993,968),(996,984)]
hall=hallN[::-1]+m(hallN)
stairN=[(860,1002),(950,1002),(956,996),(964,990),(974,986),(984,984),(996,984)]
landN=[(996,984),(1012,984),(1014,994),(1038,995),(1038,1006),(1046,1006)]
corrN=[(1046,1006),(1046,1002),(1502,1002)]
nicheN=[(989,957),(997,945),(1022,951),(1036,962),(1032,970),(1032,980),(1012,984)]
rockN=[(605,977),(609,974),(614,976),(618,982),(618,987),(613,990),(607,987),(604,981)]
bodyN=[(906,944),(918,945),(928,952),(935,960),(928,968),(918,975),(906,976),(911,966),(912,960),(911,954)]
ringN=[(881,936),(886,944),(896,942),(906,944)]; ringN2=[(881,984),(886,976),(896,978),(906,976)]
west=[(696,1011),(672,1010),(662,1005),(652,996),(643,992),(625,992),(613,1000),(604,1014)]
west=west+m(west)[::-1]
W=open('walls.svg').read()
tr=lambda i:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',re.search(f'id="wall-t{i}".*? d="([^"]+)"',W)[1])]
pil={i:tr(i) for i in('3b911','6afe6','fb505','05f34')}
holes=list(pil.values())+[bodyN,m(bodyN),rockN,m(rockN)]
out=hall+m(landN+corrN)[1:]+(landN+corrN)[::-1][:-1]
s=area(out)
F=" ".join([d(out,1)]+[d(h if area(h)*s<0 else h[::-1],1) for h in holes])
w=lambda i,P,z=False:f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(P,z)}"/>'
f=lambda i,l,D:f'<path id="{i}" class="rm-f-floor_field" data-layer="{l}" d="{D}"/>'
g=lambda i,n,*L:f'<g id="{i}" data-name="{n}">\n'+"\n".join(L)+'\n</g>\n'
b=g('hall','Hall',f('floor-1','floor-L0',F),w('wall-tac1aa',hall),w('ledge-t85a2f',west),w('wall-1',rockN,1),w('wall-2',m(rockN),1),
 *[w('wall-t'+i,P,1) for i,P in pil.items()],
 w('wall-td4a2f',bodyN,1),w('wall-t6c7a0',m(bodyN),1),w('wall-3',ringN),w('wall-4',ringN2),w('wall-5',m(ringN)),w('wall-6',m(ringN2)),
 w('wall-7',nicheN),w('wall-8',m(nicheN)))
b+=g('landing','Stairs and landing',w('wall-t26d59',stairN),w('wall-t5b510',m(stairN)),w('wall-t61b94',landN),w('wall-t9b4a5',m(landN)))
b+=g('corridor','Corridor',w('wall-t7b712',corrN),w('wall-tb97bb',m(corrN)),w('wall-9',[(1437,1002),(1437,1011)]),w('wall-t6de2e',[(1437,1037),(1437,1046)]),
 f('floor-2','context','M1502,1002 L1546,1002 L1546,1046 L1502,1046 Z'))
S=open('drawing.svg').read()
import re as r
b=r.sub(r'(id="wall-(?:9|t6de2e)" class="rm-s-wall)"',r'\1_built"',b)
open('out/drawing.svg','w').write(S.replace('</svg>',b+'</svg>'))
