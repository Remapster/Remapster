# Floors and walls of the whole map, from measured numbers.
import re
F='rm-f-floor_built'; W='rm-s-wall_built'
P=lambda pts:' '.join(f'{x},{y}' for x,y in pts)
D=lambda pts:'M'+' L'.join(f'{x},{y}' for x,y in pts)
g={}
def area(i,n): g[i]=[n]; return g[i]
N=[0]
def fl(a,i,*rings,layer='floor-L0'):
    N[0]+=1; i=f'floor-{N[0]}'
    d=' '.join(D(r)+' Z' for r in rings)
    a.append(f'<path id="{i}" class="{F}" data-layer="{layer}" d="{d}"/>')
def w(a,i,pts): a.append(f'<path id="{i}" class="{W}" data-layer="walls" d="{D(pts)}"/>')
# octagon round chamber; a side with a corridor stands 27 px out, a closed one 23
def octa(cx,cy,open_):
    o=[]
    n,e,s,ww=[7 if k in open_ else 13 for k in 'NESW']
    r=lambda k:29 if k in open_ else 23
    # diagonals: |dx|+|dy| = 36
    return dict(NW1=(cx-n,cy-36+n),NE1=(cx+n,cy-36+n),NE2=(cx+36-e,cy-e),SE1=(cx+36-e,cy+e),
      SE2=(cx+s,cy+36-s),SW1=(cx-s,cy+36-s),SW2=(cx-36+ww,cy+ww),NW2=(cx-36+ww,cy-ww))
A=octa(1024,800,'NSW'); B=octa(960,928,'ES'); C=octa(832,992,'NEW')
ring=['NW1','NE1','NE2','SE1','SE2','SW1','SW2','NW2']
a=area('chamber-north','North chamber')
fl(a,'floor-chamber-north',[A[k] for k in ring])
w(a,'wall-te6298',[(1031,743),A['NE1'],A['NE2'],A['SE1'],A['SE2'],(1031,857)])
a=area('corridor-north','Corridor to the north passage')
fl(a,'floor-corridor-north',[(1017,771),(1017,729),(1064,729),(1064,743),(1031,743),(1031,771)])
w(a,'wall-tf5002',[A['NW2'],A['NW1'],(1017,729),(1064,729)])
w(a,'wall-3',[(1031,743),(1064,743)])
a=area('corridor-northwest','Corridor to the west passage')
fl(a,'floor-corridor-northwest',[(995,793),(907,793),(907,807),(995,807)])
w(a,'wall-t6615b',[(907,793),A['NW2']])
w(a,'wall-tbf996',[(907,807),A['SW2'],A['SW1'],(1017,871),(1069,871)])
a=area('corridor-hall-west','Corridor between the north chamber and the square hall')
fl(a,'floor-corridor-hall-west',[(1017,829),(1031,829),(1031,857),(1069,857),(1069,871),(1017,871)])
w(a,'wall-t70967',[(1031,857),(1069,857)])
a=area('square-hall','Square hall')
fl(a,'floor-square-hall',[(1069,845),(1108,845),(1120,857),(1132,845),(1171,845),(1171,884),(1159,896),(1171,908),(1171,947),(1132,947),(1120,935),(1108,947),(1069,947),(1069,908),(1081,896),(1069,884)])
w(a,'wall-t3606e',[(1069,857),(1069,845),(1108,845),(1120,857),(1132,845),(1171,845),(1171,857)])
w(a,'wall-t42d70',[(1069,871),(1069,884),(1081,896),(1069,908),(1069,921)])
w(a,'wall-te78e8',[(1069,935),(1069,947),(1108,947),(1120,935),(1132,947),(1145,947)])
w(a,'wall-t0cf94',[(1159,947),(1171,947),(1171,908),(1159,896),(1171,884),(1171,871)])
a=area('corridor-east','Corridor to the east passage')
fl(a,'floor-corridor-east',[(1171,857),(1320,857),(1320,871),(1171,871)])
w(a,'wall-t8b8be',[(1171,857),(1320,857)])
w(a,'wall-t522de',[(1171,871),(1320,871)])
a=area('corridor-southeast','Corridor south of the square hall')
fl(a,'floor-corridor-southeast',[(1145,947),(1159,947),(1159,985),(1189,985),(1189,999),(1145,999)])
w(a,'wall-tce412',[(1145,947),(1145,999),(1189,999)])
w(a,'wall-t0d1',[(1159,947),(1159,985),(1189,985)])
a=area('chamber-middle','Middle chamber')
fl(a,'floor-chamber-middle',[B[k] for k in ring])
w(a,'wall-t9b074',[(953,1037),B['SW1'],B['SW2'],B['NW2'],B['NW1'],B['NE1'],B['NE2'],(1069,921)])
a=area('corridor-middle-east','Corridor between the middle chamber and the square hall')
fl(a,'floor-corridor-middle-east',[(989,921),(1069,921),(1069,935),(989,935)])
w(a,'wall-tb9dc0',[(1069,935),B['SE1'],B['SE2'],(967,1037)])
a=area('corridor-middle-south','Corridor between the middle chamber and the long hall')
fl(a,'floor-corridor-middle-south',[(953,957),(967,957),(967,1037),(953,1037)])
a=area('chamber-west','West chamber')
fl(a,'floor-chamber-west',[C[k] for k in ring])
w(a,'wall-tfb7de',[(775,1032),(775,999),C['SW2'],C['SW1'],C['SE2'],C['SE1'],(889,999),(889,1037)])
a=area('corridor-west-north','Corridor north of the west chamber')
fl(a,'floor-corridor-west-north',[(825,875),(839,875),(839,963),(825,963)])
w(a,'wall-t154da',[(839,875),C['NE1'],C['NE2'],(903,985),(903,1037)])
w(a,'wall-t1b035',[(825,875),C['NW1'],C['NW2'],(761,985),(761,1032)])
a=area('corridor-west','Corridor west of the west chamber')
fl(a,'floor-corridor-west',[(803,985),(803,999),(775,999),(775,1032),(761,1032),(761,985)])
a=area('corridor-west-east','Corridor between the west chamber and the long hall')
fl(a,'floor-corridor-west-east',[(861,985),(903,985),(903,1037),(889,1037),(889,999),(861,999)])
a=area('long-hall','Long hall')
m=lambda pts:[(1856-x,y) for x,y in pts]
low=[(877,1037),(877,1060),(905,1088)]
strip=[(905,1106),(890,1091),(890,1148),(877,1161)]
end=[(877,1209),(890,1222)]
L=low+strip+end
fl(a,'floor-long-hall',L+m(L)[::-1])
w(a,'wall-t2388c',m([(889,1037)]+low+[(905,1126)]))
w(a,'wall-taad7e',[(889,1037)]+low+[(905,1126)])
w(a,'wall-t499a6',[(903,1037),(953,1037)])
w(a,'wall-t59e5a',strip+[(877,1177)])
w(a,'wall-t85e8c',m(strip+[(877,1177)]))
w(a,'wall-tbe69e',[(877,1191)]+end+m([(877,1191)]+end)[::-1])
a=area('corridor-southwest','Corridor to the south-west passage')
fl(a,'floor-corridor-southwest',[(877,1177),(825,1177),(825,1288),(839,1288),(839,1191),(877,1191)])
w(a,'wall-t96a90',[(877,1177),(825,1177),(825,1288)])
w(a,'wall-tbc104',[(877,1191),(839,1191),(839,1288)])
a=area('corridor-south','Corridor to the south passage')
fl(a,'floor-corridor-south',[(979,1177),(1031,1177),(1031,1221),(1017,1221),(1017,1191),(979,1191)])
w(a,'wall-td2a0c',[(979,1177),(1031,1177),(1031,1221)])
w(a,'wall-t0d2',[(979,1191),(1017,1191),(1017,1221)])
a=area('passages','Ways past the passages')
for i,x0,y0,x1,y1 in [('west-north',825,839,839,875),('northwest',871,793,907,807),('east',1320,857,1356,871),('north',1064,729,1100,743),
  ('south',1017,1221,1031,1257),('southeast',1189,985,1225,999),('west',761,1032,775,1068),('southwest',825,1288,839,1324)]:
    fl(a,'floor-way-'+i,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],layer='context')
s=open('drawing.svg').read()
body=''
for k,v in g.items(): body+=f'<g id="{k}" data-name="{v[0]}">\n'+'\n'.join(v[1:])+'\n</g>\n'
body=body.replace('wall-t0d1','wall-1').replace('wall-t0d2','wall-2')
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
