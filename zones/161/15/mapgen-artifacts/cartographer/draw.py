import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
rot=lambda q:[(1984-x,1984-y) for x,y in q]
mir=lambda q:[(1984-x,y) for x,y in q]
G={}; N={}
names=[('hall-nw','North-west hall'),('hall-ne','North-east hall'),('hall-se','South-east hall'),('hall-sw','South-west hall'),
('rotunda-nw','North-west rotunda'),('rotunda-ne','North-east rotunda'),('rotunda-se','South-east rotunda'),('rotunda-sw','South-west rotunda'),
('north-way','North way'),('south-way','South way'),('great-hall','Great hall')]
for i,_ in names: G[i]=[]
def el(area,kind,layer,cls,q,close=False,extra=''):
    N[kind]=N.get(kind,0)+1
    d='M'+' L'.join('%d,%d'%p for p in q)+(' Z' if close else '')
    G[area].append(f'<path id="{kind}-{N[kind]}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>')
F='rm-f-floor_built';W='rm-s-wall_built'
fl=lambda a,q,l='floor-L0',e='':el(a,'floor',l,F,q,True,e)
wa=lambda a,q:el(a,'wall','walls',W,q)
# corner halls with their ways (8 yalm)
g=P('883,810 867,794 810,794 810,726 726,726 726,810 810,810 810,806 861,806 874,819')
for a,t in (('hall-nw',g),('hall-ne',mir(g)),('hall-se',rot(g)),('hall-sw',rot(mir(g)))): fl(a,t); wa(a,t)
# rotundas (-4), balconies on the upper level
ring=P('883,810 890,806 902,806 909,810 918,819 922,826 922,838 918,845 909,854 902,858 890,858 883,854 874,845 870,838 870,826 874,819')
arcs=[ring[0:4],ring[4:8],ring[8:12],ring[12:16]]
balc=[P('874,819 881,826 890,817 883,810'),P('874,845 881,838 890,847 883,854'),P('918,845 911,838 902,847 909,854')]
for a,f in (('rotunda-nw',lambda q:q),('rotunda-ne',mir),('rotunda-se',rot),('rotunda-sw',lambda q:rot(mir(q)))):
    fl(a,f(ring))
    for b in balc: fl(a,f(b),'floor-L1')
    for r in arcs: wa(a,f(r))
    for b in balc:
        el(a,'ledge','walls',W,f(b)); el(a,'wall','walls-hidden',W,[f(b)[0],f(b)[3]])
# ways at -4, with the passage in the middle
way=P('909,810 922,797 922,730 1062,730 1062,797 1075,810 1066,819 1050,803 1050,742 998,742 998,749 986,749 986,742 934,742 934,803 918,819')
for a,f,end in (('north-way',lambda q:q,808),('south-way',rot,1158)):
    fl(a,f(way)); w=f(way); wa(a,w[0:6]); wa(a,w[6:11]); wa(a,w[11:16])
    y=749 if end==808 else 1235
    fl(a,[(986,y),(998,y),(998,end),(986,end)],'context')
# great hall: quarters at 4, sunken cross at 0, the hole at the crossing
h='great-hall'
hole=P('980,980 992,978 1004,980 1006,992 1004,1004 992,1006 980,1004 978,992')
qw=P('874,845 858,861 858,934 918,934 918,980 980,980 980,918 918,918 918,922 870,922 870,867 883,854')
qn=P('1066,845 1050,861 1050,918 1004,918 1004,980 1066,980 1066,918 1062,918 1062,867 1075,854')
cn=P('918,845 931,858 998,858 998,918 1004,918 1004,980 992,978 980,980 980,918 986,918 986,870 925,870 909,854')
ce=P('1110,845 1126,861 1126,998 1066,998 1066,1004 1004,1004 1006,992 1004,980 1066,980 1066,986 1114,986 1114,867 1101,854')
for q in (qw,qn,cn,ce): fl(h,q); fl(h,rot(q))
for q in (P('883,854 870,867 870,922 918,922 918,918 986,918 986,870 925,870 909,854'),
 P('874,845 858,861 858,934 918,934 918,986 858,986 858,1123 874,1139'),
 P('918,845 931,858 998,858 998,918 1050,918 1050,861 1066,845'),
 P('1075,854 1062,867 1062,918 1066,918 1066,986 1114,986 1114,867 1101,854')): wa(h,q); wa(h,rot(q))
for q in (P('918,980 980,980 980,918'),P('1066,980 1004,980 1004,918')): el(h,'ledge','walls',W,q); el(h,'ledge','walls',W,rot(q))
el(h,'wall','walls','rm-s-wall',hole,True,' data-hole="1"')
s=open('drawing.svg').read()
body=''.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(G[i])+'\n</g>\n' for i,n in names)
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
