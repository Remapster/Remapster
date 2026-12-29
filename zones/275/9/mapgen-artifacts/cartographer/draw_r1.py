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
    n,e,s,ww=[9 if k in open_ else 13 for k in 'NESW']
    r=lambda k:29 if k in open_ else 23
    # diagonals: |dx|+|dy| = 36
    return dict(NW1=(cx-n,cy-36+n),NE1=(cx+n,cy-36+n),NE2=(cx+36-e,cy-e),SE1=(cx+36-e,cy+e),
      SE2=(cx+s,cy+36-s),SW1=(cx-s,cy+36-s),SW2=(cx-36+ww,cy+ww),NW2=(cx-36+ww,cy-ww))
A=octa(1024,800,'NSW'); B=octa(960,928,'ES'); C=octa(832,992,'NEW')
ring=['NW1','NE1','NE2','SE1','SE2','SW1','SW2','NW2']
def jamb(p,inn,out):
    # doorway jamb at a chamber mouth, from the chamber's corner to the corridor's wall
    (x,y),(a,b),(c,d)=p,inn,out
    return [(x,y),(x+3*a,y+3*b),(x+3*a+2*c,y+3*b+2*d),(x+2*c,y+2*d)]
E_,W_,N_,S_=(1,0),(-1,0),(0,-1),(0,1)
R=lambda l:l[::-1]
a=area('chamber-north','North chamber')
fl(a,'',[A[k] for k in ring])
w(a,'wall-te6298',[(1033,745)]+R(jamb(A['NE1'],W_,N_))+[A['NE2'],A['SE1']]+jamb(A['SE2'],W_,S_)+[(1033,855)])
a=area('corridor-north','Corridor to the north passage')
fl(a,'',[(1015,773),(1015,727),(1064,727),(1064,745),(1033,745),(1033,773)])
w(a,'wall-tf5002',R(jamb(A['NW2'],S_,W_))[-1:]+jamb(A['NW1'],E_,N_)+[(1015,727),(1064,727),(1064,730)])
w(a,'wall-3',[(1033,745),(1064,745),(1064,742)])
a=area('corridor-northwest','Corridor to the west passage')
fl(a,'',[(997,791),(907,791),(907,809),(997,809)])
w(a,'wall-t6615b',[(907,791)]+R(jamb(A['NW2'],S_,W_)))
w(a,'wall-tbf996',[(907,809)]+R(jamb(A['SW2'],N_,W_))+jamb(A['SW1'],E_,S_)+[(1015,873),(1064,873),(1064,870),(1069,870)])
a=area('corridor-hall-west','Corridor between the north chamber and the square hall')
fl(a,'',[(1015,827),(1033,827),(1033,855),(1064,855),(1064,858),(1069,858),(1069,870),(1064,870),(1064,873),(1015,873)])
w(a,'wall-t70967',[(1033,855),(1064,855),(1064,858),(1069,858)])
a=area('square-hall','Square hall')
fl(a,'floor-square-hall',[(1069,845),(1108,845),(1120,857),(1132,845),(1171,845),(1171,884),(1159,896),(1171,908),(1171,947),(1132,947),(1120,935),(1108,947),(1069,947),(1069,908),(1081,896),(1069,884)])
w(a,'wall-t3606e',[(1069,858),(1069,845),(1108,845),(1120,857),(1132,845),(1171,845),(1171,858)])
w(a,'wall-t42d70',[(1069,870),(1069,884),(1081,896),(1069,908),(1069,922)])
w(a,'wall-te78e8',[(1069,934),(1069,947),(1108,947),(1120,935),(1132,947),(1146,947)])
w(a,'wall-t0cf94',[(1158,947),(1171,947),(1171,908),(1159,896),(1171,884),(1171,870)])
a=area('corridor-east','Corridor to the east passage')
fl(a,'',[(1171,858),(1176,858),(1176,855),(1320,855),(1320,873),(1176,873),(1176,870),(1171,870)])
w(a,'wall-t8b8be',[(1171,858),(1176,858),(1176,855),(1320,855),(1320,858)])
w(a,'wall-t522de',[(1171,870),(1176,870),(1176,873),(1320,873),(1320,870)])
a=area('corridor-southeast','Corridor south of the square hall')
fl(a,'',[(1146,947),(1158,947),(1158,952),(1161,952),(1161,983),(1189,983),(1189,1001),(1143,1001),(1143,952),(1146,952)])
w(a,'wall-tce412',[(1146,947),(1146,952),(1143,952),(1143,1001),(1189,1001),(1189,998)])
w(a,'wall-t0d1',[(1158,947),(1158,952),(1161,952),(1161,983),(1189,983),(1189,986)])
a=area('chamber-middle','Middle chamber')
fl(a,'',[B[k] for k in ring])
w(a,'wall-t9b074',[(954,1037),(954,1032),(951,1032)]+R(jamb(B['SW1'],E_,S_))+[B['SW2'],B['NW2'],B['NW1'],B['NE1']]+jamb(B['NE2'],S_,E_)+[(1064,919),(1064,922),(1069,922)])
a=area('corridor-middle-east','Corridor between the middle chamber and the square hall')
fl(a,'',[(987,919),(1064,919),(1064,922),(1069,922),(1069,934),(1064,934),(1064,937),(987,937)])
w(a,'wall-tb9dc0',[(1069,934),(1064,934),(1064,937)]+R(jamb(B['SE1'],N_,E_))+jamb(B['SE2'],W_,S_)+[(969,1032),(966,1032),(966,1037)])
a=area('corridor-middle-south','Corridor between the middle chamber and the long hall')
fl(a,'',[(951,955),(969,955),(969,1032),(966,1032),(966,1037),(954,1037),(954,1032),(951,1032)])
a=area('chamber-west','West chamber')
fl(a,'',[C[k] for k in ring])
w(a,'wall-tfb7de',[(774,1032),(777,1032),(777,1001)]+R(jamb(C['SW2'],N_,W_))+[C['SW1'],C['SE2']]+jamb(C['SE1'],N_,E_)+[(887,1001),(887,1032),(890,1032),(890,1037)])
a=area('corridor-west-north','Corridor north of the west chamber')
fl(a,'',[(823,875),(841,875),(841,965),(823,965)])
w(a,'wall-t154da',[(841,875)]+R(jamb(C['NE1'],W_,N_))+jamb(C['NE2'],S_,E_)+[(905,983),(905,1032),(902,1032),(902,1037)])
w(a,'wall-t1b035',[(823,875)]+R(jamb(C['NW1'],E_,N_))+jamb(C['NW2'],S_,W_)+[(759,983),(759,1032),(762,1032)])
a=area('corridor-west','Corridor west of the west chamber')
fl(a,'',[(805,983),(805,1001),(777,1001),(777,1032),(759,1032),(759,983)])
a=area('corridor-west-east','Corridor between the west chamber and the long hall')
fl(a,'',[(859,983),(905,983),(905,1032),(902,1032),(902,1037),(890,1037),(890,1032),(887,1032),(887,1001),(859,1001)])
a=area('long-hall','Long hall')
m=lambda pts:[(1856-x,y) for x,y in pts]
low=[(877,1037),(877,1060),(905,1088)]
strip=[(905,1106),(890,1091),(890,1148),(877,1161)]
end=[(877,1209),(890,1222)]
L=low+strip+end
fl(a,'floor-long-hall',L+m(L)[::-1])
w(a,'wall-t2388c',m([(890,1037)]+low+[(905,1126)]))
w(a,'wall-taad7e',[(890,1037)]+low+[(905,1126)])
w(a,'wall-t499a6',[(902,1037),(954,1037)])
w(a,'wall-t59e5a',strip+[(877,1178)])
w(a,'wall-t85e8c',m(strip+[(877,1178)]))
w(a,'wall-tbe69e',[(877,1190)]+end+m([(877,1190)]+end)[::-1])
a=area('corridor-southwest','Corridor to the south-west passage')
fl(a,'',[(877,1178),(872,1178),(872,1175),(823,1175),(823,1288),(841,1288),(841,1193),(872,1193),(872,1190),(877,1190)])
w(a,'wall-t96a90',[(877,1178),(872,1178),(872,1175),(823,1175),(823,1288),(826,1288)])
w(a,'wall-tbc104',[(877,1190),(872,1190),(872,1193),(841,1193),(841,1288),(838,1288)])
a=area('corridor-south','Corridor to the south passage')
fl(a,'',[(979,1178),(984,1178),(984,1175),(1033,1175),(1033,1221),(1015,1221),(1015,1193),(984,1193),(984,1190),(979,1190)])
w(a,'wall-td2a0c',[(979,1178),(984,1178),(984,1175),(1033,1175),(1033,1221),(1030,1221)])
w(a,'wall-t0d2',[(979,1190),(984,1190),(984,1193),(1015,1193),(1015,1221),(1018,1221)])
a=area('passages','Ways past the passages')
for x0,y0,x1,y1 in [(823,839,841,875),(871,791,907,809),(1320,858,1356,870),(1064,730,1100,742),
  (1018,1221,1030,1257),(1189,986,1225,998),(762,1032,774,1068),(826,1288,838,1324)]:
    fl(a,'',[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],layer='context')
s=re.sub(r'<g id=.*</g>\s*','',open('drawing.svg').read(),flags=re.S)
body=''
for k,v in g.items(): body+=f'<g id="{k}" data-name="{v[0]}">\n'+'\n'.join(v[1:])+'\n</g>\n'
body=body.replace('wall-t0d1','wall-1').replace('wall-t0d2','wall-2')
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
