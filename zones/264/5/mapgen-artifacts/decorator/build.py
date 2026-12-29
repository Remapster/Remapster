# Writes my shapes into out/decor.svg from the placed, empty decor.svg.
import re
s=open('decor.svg').read()
s=re.sub(r'(<g id="[^"]*" data-name="[^"]*">\n).*?(</g>)',r'\1\2',s,flags=re.S)  # the placed file holds the last round's shapes
def smooth(p):
    n=len(p); m=lambda a,b:(round((a[0]+b[0])/2),round((a[1]+b[1])/2))
    a=m(p[-1],p[0]); d=f'M{a[0]},{a[1]}'
    for i in range(n):
        e=m(p[i],p[(i+1)%n]); d+=f' Q{p[i][0]},{p[i][1]} {e[0]},{e[1]}'
    return d+' Z'
wood=[(772,930),(800,868),(872,846),(940,850),(1010,832),(1090,848),(1170,838),(1238,862),(1300,900),(1332,960),(1326,1020),(1346,1080),(1318,1150),(1250,1190),(1190,1214),(1130,1246),(1050,1232),(980,1240),(900,1214),(830,1196),(780,1150),(752,1090),(764,1010)]
def tree(i,x,y,k=1,flip=False):
    w,h=44*k,52*k
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ''
    return f'<use id="{i}" data-layer="decorations" href="#rm-tree" x="{x-22*k:g}" y="{y-50*k:g}" width="{w:g}" height="{h:g}"{t}/>'
add={'wood':[f'<path id="wood-canopy" data-layer="decorations" class="rm-s-wood" data-tree="canopy" d="{smooth(wood)}"/>'],
'hollow-trunk':['<path id="trunk-west" data-layer="landmarks" class="rm-f-tree" d="M1015,972 L1014,970 L1013,973 L1012,972 L1012,981 L1013,985 L1012,989 L1012,994 L1013,992 L1014,994 L1015,993 Z"/>',
'<path id="trunk-east" data-layer="landmarks" class="rm-f-tree" d="M1025,973 L1026,971 L1027,973 L1028,971 L1028,978 L1027,982 L1028,986 L1028,993 L1027,992 L1026,995 L1025,993 Z"/>'],
'east-clearing':[tree('clearing-tree-1',1242,1076),tree('clearing-tree-2',1201,1107,.93,True)]}
import re
# Single trees where the wood's own fill finds no room; same size as the trees compose fills it with.
def crown(i,x,y,w=33,flip=False):
    k=w/60; t=f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ''
    return f'<use id="{i}" data-layer="decorations" href="#rm-canopy" x="{x-30*k:g}" y="{y-54*k:g}" width="{w:g}" height="{56*k:g}"{t}/>'
C=[(1061,1114,29),(981,1046,33),(928,1034,29),(929,1059,31),(854,1041,31),(829,982,33),(852,985,31),(989,995,31)]
add['wood']+=[crown(f'bank-tree-{n+1}',*c,flip=n%2==1) for n,c in enumerate(C)]
for g,l in add.items():
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s); assert n==1
open('out/decor.svg','w').write(s)
