import re
out={k:[] for k in 'terraces top-arena fountain-arena garden-arena west-arena conflux-arena'.split()}
def st(area,i,lines):
    d=' '.join(f'M{a},{b} L{c},{e}' for a,b,c,e in lines)
    out[area].append(f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
for i,(y0,y1) in enumerate([(807,833),(935,961),(1191,1217),(1319,1345)],1):
    st('terraces',f'stairs.long-{i}',[(x,y0,x,y1) for x in range(977,1090,5)])
st('top-arena','stairs.top-west',[(1087,679,1087,705),(1082,679,1082,705),(1077,679,1077,700),(1072,679,1072,694),(1067,679,1067,687)])
st('top-arena','stairs.top-east',[(x,679,x,705) for x in range(1360,1401,5)])
st('fountain-arena','stairs.fountain-north',[(635,y,661,y) for y in range(708,749,5)])
st('fountain-arena','stairs.fountain-south',[(635,1021,661,1021),(635,1026,661,1026),(635,1031,658,1031),(635,1036,651,1036),(635,1041,641,1041)])
st('garden-arena','stairs.garden-east',[(x,1191,x,1217) for x in range(1360,1401,5)])
L='data-layer="landmarks"'; B='rm-f-paper rm-s-building'
def lm(a,i,d,c=B,extra=''): out[a].append(f'<path id="{i}" {L} class="{c}" {extra}d="{d}"/>')
def dec(a,i,d): out[a].append(f'<path id="{i}" {L} class="rm-s-decoration" d="{d}"/>')
# basin and fountain
inner='M749,846 L803,846 L814,857 L814,911 L803,922 L749,922 L738,911 L738,857 Z'
out['fountain-arena'].append(f'<path id="water.basin" data-layer="water" class="rm-f-pond" d="{inner}"/>')
rim='M757,837 L795,837 L806,833 L827,854 L822,865 L822,903 L827,914 L806,935 L795,931 L757,931 L746,935 L725,914 L730,903 L730,865 L725,854 L746,833 Z'
lm('fountain-arena','basin.rim',rim+' '+inner,'rm-f-paper','fill-rule="evenodd" ')
dec('fountain-arena','basin.rim-edge',rim)
lm('fountain-arena','fountain','M770,867 L782,867 L782,873 L787,873 L787,895 L782,895 L782,901 L770,901 L770,895 L765,895 L765,873 L770,873 Z')
dec('fountain-arena','fountain.top','M772,880 L780,880 L780,888 L772,888 Z')
# corner towers: (area,id,wall corner x,y, direction of the outside)
for a,i,x,y,sx,sy in [('fountain-arena','nw',738,769,-1,-1),('fountain-arena','ne',814,769,1,-1),('fountain-arena','sw',738,999,-1,1),('fountain-arena','se',814,999,1,1),
 ('garden-arena','nw',1109,1038,-1,-1),('garden-arena','ne',1339,1038,1,-1),('garden-arena','sw',1109,1114,-1,1),('garden-arena','se',1339,1114,1,1),
 ('west-arena','sw',738,1383,-1,1),('west-arena','se',814,1383,1,1)]:
    p=lambda u,v:f'{x+sx*u},{y+sy*v}'
    n=f'tower.{a.split("-")[0]}-{i}'
    lm(a,n,f'M{p(0,-6)} L{p(13,-6)} L{p(13,13)} L{p(-6,13)} L{p(-6,0)} L{p(0,0)} Z')
    dec(a,n+'.top',f'M{p(13,13)} L{p(0,0)}')
# spires of the conflux arena, mirrored about x 1224
def m(pts): return [(2448-x,y) for x,y in pts]
def P(pts): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+' Z'
E=[(1303,1391),(1313,1386),(1326,1396),(1313,1406),(1302,1401)]
SE=[(1281,1447),(1293,1451),(1296,1468),(1279,1466),(1273,1455)]
for n,p in dict(north=[(1219,1319),(1214,1309),(1224,1294),(1234,1309),(1229,1319)],south=[(1219,1473),(1214,1483),(1224,1498),(1234,1483),(1229,1473)],east=E,west=m(E),**{'south-east':SE,'south-west':m(SE)}).items():
    lm('conflux-arena','spire.'+n,P(p))
lm('conflux-arena','rock.edge','M1280,1351 L1289,1360 L1293,1366 L1287,1373 L1280,1375 L1271,1373 L1267,1364 L1271,1354 Z')
# plants
S={'tree':(44,52,22,50),'bush-3':(32,25,16,23),'tuft':(24,16,12,15)}
def pl(a,i,s,x,y,k=1,mir=False):
    w,h,ax,ay=[round(v*k,1) for v in S[s]]
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if mir else ''
    out[a].append(f'<use id="{i}" data-layer="decorations" href="#rm-{s}" x="{x-ax:g}" y="{y-ay:g}" width="{w:g}" height="{h:g}"{t}/>')
pl('garden-arena','tree.garden-1','tree',1252,997)
pl('garden-arena','bush.garden-1','bush-3',1281,998)
pl('garden-arena','tree.garden-2','tree',1262,1072,.95,True)
pl('garden-arena','tree.garden-3','tree',1252,1118,.92)
pl('garden-arena','bush.garden-2','bush-3',1288,1093)
pl('west-arena','tree.west','tree',684,1246,.95)
pl('west-arena','bush.west','bush-3',662,1256,.92,True)
pl('conflux-arena','tree.conflux','tree',1231,1380,.92,True)
pl('conflux-arena','bush.conflux','bush-3',1260,1399,.9)
s=open('decor.svg').read()
for k,v in out.items():
    s=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda mm:mm[1]+''.join(e+'\n' for e in v),s)
open('out/decor.svg','w').write(s)
