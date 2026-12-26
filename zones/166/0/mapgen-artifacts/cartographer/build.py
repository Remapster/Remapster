import re,json
src=open('walls.svg').read()
T={}
for i,d in re.findall(r'id="wall-t(\w+)".*? d="M([^"Z]+)',src):
    T[i]=[tuple(map(int,p.split(','))) for p in d.replace('L',' ').split()]
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def drop(i,s):
    for p in P(s): T[i].remove(p)
def swap(i,a,b,s):   # replace everything from point a to point b, both included
    l=T[i]; A,B=l.index(P(a)[0]),l.index(P(b)[0]); T[i]=l[:A]+P(s)+l[B+1:]
def ext(i,pre='',post=''): T[i]=P(pre)+T[i]+P(post)
# spikes and tiny jogs of the trace
swap('9454d','804,1061','775,1061','804,1061 797,1061 784,1057 775,1061')
swap('d7c72','803,1117','824,1115','803,1117 824,1116')
swap('17658','733,797','733,780','733,797 733,782')
swap('442dc','936,1033','937,1049','937,1021 937,1049')
swap('e70a8','1245,1307','1272,1306','1245,1307 1262,1309 1272,1306')
swap('e70a8','1252,1253','1216,1256','1252,1253 1240,1254 1228,1252 1216,1256')
swap('e70a8','1135,1177','1137,1168','1135,1177 1137,1168')
swap('e70a8','1183,1263','1193,1272','1183,1263 1193,1272')
# hollow in the north-west: the chamber wall stops at its rim on both sides
l=T['e30c5']; a=l.index((566,613)); b=l.index((549,630))
north=[(599,576)]+l[1:a+1]; T['e30c5']=l[b:]
hole=P('566,613 566,621 562,630 549,630 545,621 543,613 544,608 548,605 557,607')
# gaps on the outer bends, along the edge of the texture
ext('e30c5',post='892,1001 906,1002 912,1007')
ext('9454d',post='573,1260 573,1252')
ext('70956',pre='573,1244 573,1240',post='732,1212')
ext('d7c72',pre='740,1212 748,1212')
ext('81dd0',pre='1034,1192 1030,1194 1021,1193',post='970,1130 957,1129 947,1123')
ext('e70a8',post='1174,1117 1181,1112 1188,1102 1192,1095')
ext('a21f8',pre='937,1021')
ext('dd095',pre='974,930 982,927 988,922 993,916 998,910 1001,901',post='1148,810 1160,809 1168,805 1173,799 1183,790')
ext('1659c',pre='1247,726 1242,733 1235,737 1232,741 1222,745 1206,745 1199,750 1193,758 1193,772')
ext('9bae6',pre='1439,598 1435,604 1428,607 1425,612 1415,616 1398,618 1389,624 1385,632 1385,643',post='1370,669 1364,672 1360,677 1350,681 1342,681')
ext('f2f73',pre='1456,558 1450,566 1449,579')
ext('cc486',post='942,922 935,925 929,922')
ext('17658',pre='804,885 801,879 799,872 794,867',post='791,734 797,730 799,725 804,720 808,712')
ext('54790',pre='643,1244 643,1236',post='732,1283')
ext('e2e15',post='643,1252')
ext('b367a',post='740,1283')
R=lambda i:T[i][::-1]
def chain(*ps):
    o=[]
    for p in ps:
        if o and o[-1]!=p[0]: print('JOIN',o[-1],p[0])
        o+=p[1:] if o and o[-1]==p[0] else p
    return o
d_=lambda p,z='':'M'+' L'.join(f'{x},{y}' for x,y in p)+z
hE=P('740,1212 740,1219 755,1219 755,1277 740,1277 740,1283')
hW=P('732,1212 732,1219 717,1219 717,1277 732,1277 732,1283')
hN=P('573,1244 579,1244 579,1229 637,1229 637,1244 643,1244')
hS=P('573,1252 579,1252 579,1267 637,1267 637,1252 643,1252')
T['1049e'][-1]=(616,576)
# outer edge of the north caves: cut -> hall doors -> dead ends -> Beaucedine -> back to the cut
cut=T['1049e'][-1]
outer=chain(north,hole[:4],T['e30c5'],T['9454d'],T['70956'][:1],T['70956'][1:],T['d7c72'],
  R('81dd0'),T['e70a8'],R('442dc'),T['a21f8'],T['dd095'],R('1659c'),R('53bb5'),R('9bae6'),R('f2f73'),T['66b15'],T['1049e'])
isl=chain(T['cc486'],T['6db87'],T['17658'])
south=chain(R('e2e15'),T['b367a'],R('54790'))
# north tunnel: a covered way from its mouth (585,617)-(602,624) to the cut
way_w=north[:north.index((585,617))+1]; stub=north[north.index((585,617)):]
k=T['1049e'].index((605,617)); way_e=[(602,624)]+T['1049e'][k:]; T['1049e']=T['1049e'][:k]+[(602,624)]
outer=outer[len(way_w)-1:len(outer)-len(way_e)+1]; assert outer[0]==(585,617)
if outer[-1]!=(602,624): outer.append((602,624))
nat='rm-f-floor_field'; blt='rm-f-floor_built'
def fl(i,cls,layer,d,x=''): return f'<path id="{i}" class="{cls}" data-layer="{layer}"{x} d="{d}"/>'
def w(i,cls='rm-s-wall'): return f'<path id="wall-t{i}" class="{cls}" data-layer="walls" d="{d_(T[i])}"/>'
def wb(i,p): return f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d_(p)}"/>'
G=[('north-caves','North Caves',[fl('floor-1',nat,'floor-L0',d_(outer,'Z')+' '+d_(isl[:-1] if isl[0]==isl[-1] else isl,'Z'),' fill-rule="evenodd"'),
  f'<path id="wall-1" class="rm-s-wall" data-layer="walls" d="{d_(stub)}"/>',
  f'<path id="wall-2" class="rm-s-wall" data-layer="walls" data-hole="1" d="{d_(hole,"Z")}"/>']+
  [w(i) for i in 'e30c5 9454d 70956 d7c72 81dd0 e70a8 442dc a21f8 dd095 1659c 53bb5 9bae6 f2f73 66b15 1049e cc486 6db87 17658'.split()]),
 ('north-way','North Way',[fl('floor-8','rm-f-paper','floor-L0',d_(way_w+way_e,'Z')),
  f'<path id="wall-3" class="rm-s-trail" data-layer="walls" d="{d_(way_w)}"/>',
  f'<path id="wall-4" class="rm-s-trail" data-layer="walls" d="{d_(way_e)}"/>']),
 ('south-caves','South Caves',[fl('floor-2',nat,'floor-L0',d_(south,'Z'))]+[w(i) for i in ('e2e15','b367a','54790')]+['<path id="ledge-tfe22d" class="rm-s-wall" data-layer="walls" d="M664,1315 L678,1314"/>']),
 ('west-hall','West Hall',[fl('floor-3',blt,'floor-L0',d_(hN+hS[::-1],'Z')),wb('wall-te7dbc',hN),wb('wall-t05698',hS)]),
 ('east-hall','East Hall',[fl('floor-4',blt,'floor-L0',d_(hE+hW[::-1],'Z')),wb('wall-t1d974',hE),wb('wall-t896b5',hW)]),
 ('exits','Exits',[fl('floor-5',nat,'context',d_(P('794,1484 802,1492 804,1498 816,1505 829,1513 841,1513 848,1517 853,1524 855,1531 855,1546 873,1546 873,1531 871,1524 865,1516 855,1505 835,1495 822,1494 814,1487 809,1481'),'Z'),' data-covered="no"'),
  fl('floor-6',nat,'context',d_(P('1519,536 1532,535 1551,534 1551,550 1543,553 1526,553 1518,554'),'Z'),' data-covered="no"'),
  fl('floor-7','rm-f-paper','context',d_(P('599,576 600,560 600,544 616,544 617,560 616,576'),'Z'),' data-covered="yes"')])]
s=open('drawing.svg').read()
body=''.join(f'<g id="{a}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n' for a,n,e in G)
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
print(outer[-3:],outer[0],outer[-1],south[0],south[-1],len(outer))
