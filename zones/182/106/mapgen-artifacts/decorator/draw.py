import json,re
for f in json.load(open('stops.geojson'))['features']:
    p=f['properties']; print(p['kind'],p.get('top'),p.get('fall'),p.get('beyond'),f['geometry']['coordinates'][0],p['length'])
def st(name,i,x,y,w,h,ax,ay,k=1,mirror=False):
    m=f' transform="translate({2*x} 0) scale(-1 1)"' if mirror else ''
    return f'<use id="{i}" data-layer="decorations" href="#rm-{name}" x="{x-ax*k:g}" y="{y-ay*k:g}" width="{w*k:g}" height="{h*k:g}"{m}/>'
tree=lambda i,x,y,k=1,m=False: st('tree',i,x,y,44,52,22,50,k,m)
bush=lambda i,x,y,m=False: st('bush-3',i,x,y,32,25,16,23,1,m)
L=lambda i,x1,y1,x2,y2: f'<line id="{i}" data-layer="stairs" class="rm-s-stair" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
main=['<polygon id="water.fountain" data-layer="water" class="rm-f-pond" points="939,907 989,907 1001,919 1001,969 989,981 939,981 927,969 927,919"/>',
'<path id="fountain.rim" data-layer="landmarks" class="rm-f-paper rm-s-building" fill-rule="evenodd" d="M942,898 986,898 993,894 1013,914 1010,921 1010,967 1013,974 993,994 986,990 942,990 935,994 915,974 918,967 918,921 915,914 935,894Z M939,907 989,907 1001,919 1001,969 989,981 939,981 927,969 927,919Z"/>']
for n,s,t in (('nw',1,1),('ne',-1,1),('sw',1,-1),('se',-1,-1)):
    pts=' '.join(f'{964+s*a},{944+t*b}' for a,b in ((-46,-40),(-40,-46),(-23,-29),(-29,-23)))
    main.append(f'<polygon id="fountain.beam-{n}" data-layer="landmarks" class="rm-f-paper rm-s-detail" points="{pts}"/>')
main+=['<polygon id="fountain.tower" data-layer="landmarks" class="rm-f-paper rm-s-building" points="953,935 959,928 970,928 976,935 976,953 970,960 959,960 953,953"/>',
'<rect id="fountain.tower-top" data-layer="landmarks" class="rm-f-paper rm-s-detail" x="959" y="938" width="11" height="12"/>']
for n,x,y in (('nw',900,880),('ne',1028,880),('sw',900,1008),('se',1028,1008)):
    main.append(f'<circle id="torch-{n}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="4"/>')
main+=[tree('tree-n',976,827),bush('bush-n',1004,835),tree('tree-w1',866,967,.94),tree('tree-w2',889,999,.92,True),
 tree('tree-sw',848,1052,1.05),bush('bush-sw',875,1062),tree('tree-e1',1130,943,1,True),tree('tree-e2',1210,905,.93,True),tree('tree-e3',1176,930,1.03)]
main+=[L(f'stair-e{i}',x,1059,x,1085) for i,x in enumerate(range(1290,1406,5))]
ws=[L(f'stair-w{i}',x,675,x,701) for i,x in enumerate(range(854,895,5))]
ne=[L(f'stair-ne{i}',x,675,x,701) for i,x in enumerate(range(1162,1279,5))]+[tree('tree-ne1',1360,792),tree('tree-ne2',1390,807,.94,True)]
el=[L(f'stair-s{i}',x,y,1617,y) for i,(x,y) in enumerate(((1591,1142),(1591,1147),(1591,1152),(1602,1157),(1604,1162)))]
s=open('decor.svg').read()
for g,l in (('main-platform',main),('west-stair',ws),('north-east-landing',ne),('east-landing',el)):
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s); assert n==1
open('out/decor.svg','w').write(s)
