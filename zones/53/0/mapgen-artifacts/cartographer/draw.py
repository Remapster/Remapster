import re
s=open('out/drawing.svg').read()
head=s[:s.index('</defs>')+7]
used=set(); n=[0]
def w(tid,d,layer='walls'):
    n[0]+=1
    i=tid if tid else f'wall-{n[0]}'
    assert i not in used; used.add(i)
    return f'<path id="{i}" class="rm-s-wall_built" data-layer="{layer}" d="{d}"/>'
m=[0]
def f(i,layer,d):
    m[0]+=1
    return f'<path id="floor-{m[0]}" class="rm-f-floor_built" data-layer="{layer}" d="{d}"/>'
def h(d): return w(None,d,'walls-hidden')
G={}
G['north-half','North half']=[
 f('floor-north','floor-L0','M864,736 L899,736 L899,726 L918,726 L918,736 L1000,736 L1000,694 L1022,694 L1022,736 L1056,736 L1056,874 L1066,874 L1066,893 L1056,893 L1056,928 L864,928 L864,894 L822,894 L822,872 L864,872 Z'),
 w('wall-t333c7','M822,872 L864,872 L864,736 L899,736 L899,726 L918,726 L918,736 L1000,736 L1000,694'),
 w('wall-t45228','M1022,694 L1022,736 L1056,736 L1056,874 L1066,874 L1066,893 L1056,893 L1056,928 L971,928'),
 w('wall-t45228.1','M949,928 L920,928'),
 w('wall-t1d5a7','M822,894 L864,894 L864,928 L898,928'),
 w('wall-ta0919','M883,786 L883,755 L1018,755 L1018,801'),
 w('wall-t35ca7','M883,801 L883,890 L929,890'),
 w('wall-t42cf5','M896,909 L949,909'), w('wall-tcf322','M971,909 L1037,909 L1037,878'),
 w('wall-tba53b','M1037,863 L1037,768'),
 w('wall-t665c5','M961,774 L909,774 L909,786'),
 w('wall-t79d97','M909,801 L909,832 L947,832 L947,877 L998,877'),
 w('wall-taccf8','M959,890 L1010,890 L1010,878'),
 w('wall-t30bee','M1010,863 L1010,832 L973,832 L973,787 L922,787'),
]
G['ways','Ways between the halves']=[
 f('floor-west-way','floor-L0','M898,928 L920,928 L920,992 L898,992 Z'),
 f('floor-middle-way','floor-L0','M949,928 L971,928 L971,992 L949,992 Z'),
 w('wall-t4e2b6','M898,928 L898,992'), w('wall-tc7d54','M920,928 L920,992'),
 w('wall-t4cb83','M949,928 L949,992'), w('wall-tbafff','M971,928 L971,992'),
]
def bar(i,x0,y0,x1,y1): return f(i,'floor-L1',f'M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z')
G['crossings','Crossings']=[
 bar('floor-bridge-west',883,786,909,801), bar('floor-bridge-east',1010,863,1037,878),
 bar('floor-over-north-gate',951,743,969,755), bar('floor-over-west-gate',871,823,883,841),
 bar('floor-over-middle-way-north',949,909,971,928), bar('floor-over-middle-way-south',949,992,971,1011),
 bar('floor-over-southwest-gate',871,1079,883,1097), bar('floor-over-southeast-gate',1037,1079,1049,1097),
 w(None,'M949,909 L971,909'),w(None,'M949,928 L971,928'),w(None,'M949,992 L971,992'),w(None,'M949,1011 L971,1011'),
 w(None,'M883,786 L909,786'),w(None,'M883,801 L909,801'),w(None,'M1010,863 L1037,863'),w(None,'M1010,878 L1037,878'),
 h('M883,786 L883,801'),h('M909,786 L909,801'),h('M1010,863 L1010,878'),h('M1037,863 L1037,878'),
 h('M951,755 L951,743 L969,743 L969,755'),h('M883,823 L871,823 L871,841 L883,841'),
 h('M883,1079 L871,1079 L871,1097 L883,1097'),h('M1037,1079 L1049,1079 L1049,1097 L1037,1097'),
 h('M949,909 L949,928'),h('M971,909 L971,928'),h('M949,992 L949,1011'),h('M971,992 L971,1011'),
]
G['south-half','South half']=[
 f('floor-south','floor-L0','M864,992 L1056,992 L1056,1026 L1098,1026 L1098,1048 L1056,1048 L1056,1242 L1037,1242 L1037,1229 L1007,1229 L1007,1293 L990,1293 L990,1229 L973,1229 L947,1203 L947,1165 L896,1165 L896,1229 L883,1229 L883,1242 L864,1242 L864,1149 L854,1149 L854,1130 L864,1130 Z'),
 w('wall-t57cb7','M898,992 L864,992 L864,1130 L854,1130 L854,1149 L864,1149 L864,1242'),
 w('wall-t0c290.1','M920,992 L949,992'),
 w('wall-t0c290','M971,992 L1056,992 L1056,1026 L1098,1026'),
 w('wall-t0a73d','M1098,1048 L1056,1048 L1056,1242'),
 w('wall-t9dc78','M896,1011 L949,1011'), w('wall-tb3493','M971,1011 L1024,1011'),
 w('wall-t7a540','M929,1030 L883,1030 L883,1229'),
 w('wall-tdcb98','M991,1030 L1037,1030 L1037,1229'),
 w(None,'M883,1139 L920,1139'),
 w('wall-t3f533','M896,1126 L922,1126 L922,1101 L947,1101 L947,1165'),
 w('wall-t5eeb0','M768,1299 L800,1299 L800,1274 L864,1274 L864,1242 L883,1242 L883,1229 L896,1229 L896,1165 L947,1165 L947,1203 L973,1229 L990,1229 L990,1293 L1007,1293 L1007,1229 L1037,1229 L1037,1242 L1056,1242 L1056,1274 L1171,1274 L1171,1299 L1203,1299'),
]
G['exits','Exits']=[
 f('context-north','context','M1000,694 L1022,694 L1022,679 L1064,679 L1064,657 L1000,657 Z'),
 f('context-west','context','M822,872 L785,872 L785,936 L807,936 L807,894 L822,894 Z'),
 f('context-east','context','M1098,1026 L1113,1026 L1113,984 L1135,984 L1135,1048 L1098,1048 Z'),
]
o=head+'\n'
for (i,nm),L in G.items(): o+=f'<g id="{i}" data-name="{nm}">\n'+'\n'.join(L)+'\n</g>\n'
open('out/drawing.svg','w').write(o+'</svg>\n')
