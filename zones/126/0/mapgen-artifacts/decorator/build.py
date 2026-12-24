import re,math,subprocess,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
D=(R/'drawing.svg').read_text()
def P(i,rev=False):
    d=re.search(r'id="%s"[^>]* d="([^"]*)"'%i,D).group(1)
    p=[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',d)]
    return p[::-1] if rev else p
def path(ps,z=True): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in ps)+(' Z' if z else '')
def ded(ps):
    o=[]
    for p in ps:
        if not o or o[-1]!=p:o.append(p)
    return o
out={k:[] for k in('coast','west-cave','south-cave','delkfutts-tower','snow-fields')}
def add(a,i,layer,cls,d,extra=''): out[a].append(f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"{extra}/>')
# --- sea
N=P('wall-8')+[(933,695),(943,718),(955,726),(964,727),(968,730),(970,744)]+P('wall-9')+[(1019,757),(1029,759),(1039,782),(1051,790),(1064,790)]+P('wall-10')
north=ded(N)+[(1984,560),(1984,320),(584,320)]
north=[p for p in north if p not in((584,297),)]
S2=P('wall-11',True)+[(1232,1042),(1232,1071),(1206,1072)]+P('wall-12',True)
w=P('wall-t37dae',True); S2+=w[w.index((1100,1079)):w.index((967,1079))+1]+P('wall-13',True)+P('wall-t12e16',True)[P('wall-t12e16',True).index((875,1047)):]+P('wall-t6d981',True)+P('wall-14')
south=ded(S2)+[(96,350),(96,1410),(1984,1410),(1984,806)]
holes=[P('wall-%d'%k) for k in range(22,30)]
tiny=[[(819,1112),(822,1112),(822,1115),(819,1115)],[(884,1158),(887,1158),(887,1161),(884,1161)],[(967,1096),(970,1096),(970,1099),(967,1099)],[(1045,1147),(1048,1147),(1048,1150),(1045,1150)]]
add('coast','water.sea-north','water','rm-f-water',path(north))
add('coast','water.sea-south','water','rm-f-water',' '.join(path(p) for p in[south]+holes+tiny),' fill-rule="evenodd"')
for k,t in enumerate(tiny,1): add('coast',f'sea-stack-{k}','landmarks','rm-s-water_edge',path(t))
add('snow-fields','water.pit','water','rm-f-water',path([(999,940),(1004,936),(1011,935),(1010,940),(1012,944),(1014,950),(1011,954),(1003,953),(999,946)]))
# --- conduits: axis points with half widths, a band where one is named
def conduit(a,i,ax,bands):
    L,Rr=[],[]
    n=len(ax)
    for k,(x,y,w) in enumerate(ax):
        x0,y0,_=ax[max(k-1,0)];x1,y1,_=ax[min(k+1,n-1)]
        l=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/l*w,(x1-x0)/l*w
        L.append((x+nx,y+ny));Rr.append((x-nx,y-ny))
    add(a,i,'landmarks','rm-s-decoration rm-f-snow',path(L+Rr[::-1]))
    for b in bands: add(a,f'{i}-band{b}','landmarks','rm-s-detail',path([L[b],Rr[b]],False))
conduit('snow-fields','conduit-1',[(856,817,2),(867,822,5),(880,828,2),(888,829,3),(898,834,5),(911,838,2),(919,840,3),(929,844,5),(939,851,2)],[1,4,7])
conduit('snow-fields','conduit-2',[(1094,959,2),(1102,967,5),(1110,975,2),(1117,979,2),(1130,990,5),(1138,998,2),(1142,1002,3)],[1,4])
conduit('coast','conduit-3',[(1132,1113,5),(1132,1121,3),(1132,1136,5),(1130,1147,3),(1126,1159,3),(1125,1168,5),(1125,1184,3),(1125,1198,5)],[2,5])
conduit('south-cave','conduit-4',[(1204,1153,5),(1193,1164,3),(1183,1177,5),(1177,1190,3),(1170,1206,5),(1163,1217,3),(1156,1231,5)],[2,4])
conduit('south-cave','conduit-5',[(1150,1297,5),(1154,1310,3),(1157,1328,5),(1158,1343,3),(1158,1358,5)],[2])
conduit('coast','conduit-6',[(1236,1031,5),(1241,1042,3),(1246,1049,3),(1253,1058,5)],[])
conduit('west-cave','conduit-7',[(581,728,5),(593,733,3),(610,740,5),(625,748,3),(639,755,5)],[2])
# --- great wall, open at the hall
B='rm-s-building rm-f-snow'
add('delkfutts-tower','great-wall-north','landmarks',B,path([(808,761),(797,761),(797,738),(801,734),(801,697),(808,699),(808,736),(816,739),(828,745),(816,752),(808,755)]))
add('delkfutts-tower','great-wall-south','landmarks',B,path([(808,775),(797,775),(797,798),(801,802),(801,842),(808,845),(808,800),(816,797),(828,790),(816,784),(808,781)]))
T=[(690,797),(684,791),(684,776),(688,763),(690,757),(690,751),(694,742),(697,732),(698,724),(702,717),(703,711),(701,706),(705,693),(709,705),(713,707),(717,697),(721,705),(725,704),(729,688),(733,704),(737,705),(741,697),(745,707),(749,705),(753,693),(757,706),(755,711),(755,717),(756,727),(758,744),(763,754),(768,761),(768,775),(773,782),(774,801),(765,801),(757,796),(751,793),(738,793),(729,796),(720,793),(706,790),(699,794)]
add('delkfutts-tower','delkfutts-tower-body','landmarks',B,path(T))
add('delkfutts-tower','delkfutts-tower-inner','landmarks','rm-s-detail',' '.join(path(p,False) for p in[
 [(711,712),(712,722),(706,730)],[(747,712),(746,722),(752,730)],
 [(724,711),(725,726),(729,732),(733,726),(734,711)],
 [(715,746),(717,740),(722,737)],[(743,746),(741,740),(736,737)],
 [(718,783),(721,774),(724,783)],[(734,783),(737,774),(740,783)],
 [(702,790),(702,779)],[(754,793),(754,779)]]))
s=(R/'decor.svg').read_text()
for a,x in out.items():
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(x)+'\n',s)
(R/'out/decor.svg').write_text(s)
