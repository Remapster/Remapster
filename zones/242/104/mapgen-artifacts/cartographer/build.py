import re
F='out/drawing.svg'
s=open(F).read(); head=s[:s.index('</defs>')+7]
P=lambda pts,close=False:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
mir=lambda pts:[(2048-x,y) for x,y in pts][::-1]
flipv=lambda pts:[(x,2456-y) for x,y in pts][::-1]
W='rm-s-wall_built'
n=[0]
def el(layer,cls,d,id=None,extra=''):
    if id is None: n[0]+=1; id=f'{"floor" if "floor" in layer or layer=="context" else "wall"}-{n[0]}'
    return f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>'
B='rm-f-floor_built'; U=' data-unreached="1"'
outer=[(944,722),(866,741),(792,772),(723,814),(662,866),(610,927),(568,996),(537,1070),(518,1148),(512,1228),(518,1308),(537,1386),(568,1460),(610,1529),(662,1590),(723,1642),(792,1684),(866,1715),(944,1734),(1024,1740)]
OUT=outer+mir(outer)[1:]            # from top west, down and round to top east
inL=[(986,770),(952,773),(882,790),(815,817),(753,855),(698,902),(651,957),(613,1019),(586,1086),(569,1156),(566,1190)]
inS=[(566,1266),(569,1300),(586,1370),(613,1437)]
ctxo=[(613,1437),(651,1499),(698,1554)]
inB=[(698,1554),(753,1601),(815,1639),(882,1666),(952,1683),(1024,1689),(1096,1683),(1166,1666),(1222,1645)]
inR=[(1222,1645),(1233,1639),(1295,1601),(1350,1554),(1397,1499),(1435,1437),(1462,1370),(1479,1300),(1482,1266)]
ring_in=inL+[(566,1228)]+inS+ctxo[1:]+inB[1:]+inR[1:]+[(1482,1228)]+mir(inL)+[(1024,767)]
armN=[(566,1190),(666,1190),(717,1196),(768,1215),(847,1219)]
armS=flipv(armN)                    # disc -> ring
discNW=[(847,1219),(854,1173),(879,1123),(919,1083),(969,1058),(986,1055)]
discSW=[(973,1400),(919,1373),(879,1333),(854,1283),(847,1237)]
stairN=[(661,1266),(677,1341),(699,1394),(729,1443),(766,1486),(810,1523),(858,1553),(911,1575),(973,1583)]
land=[(1075,1535),(1123,1543),(1165,1565),(1199,1599),(1222,1645)]
disc=[(1024,1049),(969,1058),(919,1083),(879,1123),(854,1173),(845,1228),(854,1283),(879,1333),(919,1373),(969,1398),(1024,1407)]
DISC=disc+mir(disc)[1:-1]
g={}
g['tower-ring']=[
 el('floor-L0',B,P(OUT+[(1024,716)],True)+' '+P(ring_in[::-1],True),'floor-ring'),
 el('floor-L0',B,P(armN+armS,True),'floor-arm-west'),
 el('floor-L0',B,P(mir(armN+armS),True),'floor-arm-east'),
 el('walls',W,P([(986,719)]+OUT+[(1062,719)]),'wall-t8481d',U),
 el('walls',W,P(inL+[(566,1266)]+inS[1:]),'wall-t0c03f',U),
 el('walls',W,P(inR+mir(inL)),'wall-tce75a',U),
 el('walls',W,P(armN),'wall-t931cb',U), el('walls',W,P(armS),'wall-arm-ws',U),
 el('walls',W,P(mir(armN)),'wall-tbbfcd',U), el('walls',W,P(mir(armS)),'wall-arm-es',U),
 el('walls-hidden',W,P([(986,770),(1024,767),(1062,770)]),'wall-ring-under',U)]
# ring inner line must not cross the arms
g['tower-ring'][4]=el('walls',W,P(inL),'wall-t0c03f',U)
g['tower-ring'].insert(5,el('walls',W,P(inS+ctxo[1:]),'wall-tcffc3',U))
g['tower-ring'][6]=el('walls',W,P(inR),'wall-tce75a',U)
g['tower-ring'].insert(7,el('walls',W,P(mir(inL)),'wall-ring-ne',U))
pit=lambda id,pts:el('walls',W,P(pts,True),id,' data-pit="1"'+U)
NW=inL+armN[1:]+discNW[1:]
SW=[(973,1400)]+discSW[1:]+armS[1:3]+[(661,1266)]+stairN[1:]
SE=[(1075,1400)]+land+inR[1:]+[(1382,1266),(1331,1260),(1280,1241),(1201,1237)]+mir(discSW)[1:-1]
rim=[(1000,1104),(985,1106),(949,1125),(920,1153),(902,1188),(896,1228),(902,1268),(920,1303),(949,1331),(985,1350),(996,1351)]
sideN=[(1005,1170),(1011,1156),(1011,1126)]        # up along the north jetty
sideS=[(1011,1330),(1011,1295),(1005,1284)]
plat=[(1005,1284),(998,1272),(980,1254),(973,1228),(980,1202),(998,1184),(1005,1170)]
bas=rim+sideS+plat[1:]+sideN[1:]
g['tower-shaft']=[
 el('floor-L0',B,P(DISC,True)+' '+P((bas+[])[::-1],True)+' '+P(mir(bas)[::-1],True),'floor-disc'),
 pit('wall-pit-nw',NW),pit('wall-pit-ne',mir(NW)),pit('wall-pit-sw',SW),pit('wall-pit-se',SE)]
g['tower-shaft']+=[pit('wall-basin-w',bas),pit('wall-basin-e',mir(bas)),
 el('walls-hidden',W,P([(986,1055),(1024,1049),(1062,1055)]),'wall-disc-n',U),
 el('walls-hidden',W,P([(973,1400),(1024,1407),(1075,1400)]),'wall-disc-s',U)]
nj=[(986,719),(986,1076),(1011,1126),(1011,1156),(1005,1170)]
sj=[(973,1583),(973,1382),(1011,1330),(1011,1295),(1005,1284)]
g['north-walkway']=[
 el('floor-L1',B,P([(1000,714),(1000,718),(986,719)]+nj[1:]+[(1011,1177),(1037,1177)]+mir(nj)+[(1048,718),(1048,714)],True),'floor-north-walkway'),
#
 el('walls',W,P([(1000,718)]+nj+[(998,1184)]),'wall-teef08'), el('walls',W,P(mir([(1000,718)]+nj+[(998,1184)])),'wall-t16b9b')]
g['south-landing']=[
 el('floor-L1',B,P([(973,1535),(973,1382),(1011,1330),(1011,1295),(1005,1284),(1010,1275),(1038,1275),(1043,1284),(1037,1295),(1037,1330),(1075,1382),(1075,1535)],True),'floor-south-landing'),
 el('floor-L0',B,P([(973,1583),(973,1530),(1075,1530)]+land+inB[::-1][1:]+[(766,1486)]+stairN[5:-1],True),'floor-16'),
 el('context',B,P([(766,1486),(729,1443)]+ctxo[1:],True),'floor-stairs-down',' data-covered="no"'),
 el('walls',W,P(sj+[(998,1272)]),'wall-tce75a-w'),
 el('walls',W,P([(1050,1272),(1043,1284),(1037,1295),(1037,1330),(1075,1382)]+land),'wall-tce75a-e'),
 el('walls',W,P(stairN[4:]),'wall-stairs-in'),
 el('walls',W,P(inB),'wall-stairs-out')]
R='rm-s-room'
platf=[(1024,1177),(998,1184),(980,1202),(973,1228),(980,1254),(998,1272),(1024,1279)]
PL=platf+mir(platf)[1:-1]
g['room-427']=[el('floor-L1',B,P(PL,True),'floor-lift'),
 el('interiors',R,P(plat[1:-1])+' '+P(mir(plat[1:-1])),'room-427-outline',' data-sub-area="427"')]
wl=[(1024,300),(970,309),(921,334),(882,373),(857,422),(848,476),(848,527),(857,582),(882,631),(921,670),(970,695),(986,698),(1000,700)]
er=[(1048,700),(1062,698),(1078,695),(1127,670),(1166,631),(1191,582),(1200,527),(1200,364)]
well=[(986,444),(986,530),(989,547),(998,563),(1010,574),(1024,578)]
WELL=well+mir(well)[1:]
g['room-428']=[
 el('floor-L0',B,P([(986,444),(1062,444),(1062,698),(1048,700),(1048,716),(1000,716),(1000,700),(986,698)],True),'floor-chamber-stairs'),
 el('floor-L1',B,P(wl+er+[(1219,364),(1219,332),(1200,332),(1200,300)],True)+' '+P(WELL[::-1],True),'floor-chamber'),
 el('interiors',R,P([(1219,332),(1200,332),(1200,300)]+wl+[(1000,718)]),'room-428-west',' data-sub-area="428"'),
 el('interiors',R,P([(1048,718)]+er+[(1219,364)]),'room-428-east',' data-sub-area="428"'),
 el('walls',W,P(WELL),'wall-td4aa0'),
 el('walls-hidden',W,P([(986,530),(986,698)]),'wall-t5ec9d'),
 el('walls-hidden',W,P([(1062,530),(1062,698)]),'wall-td2099')]
sr=[(1219,364),(1219,396),(1382,396),(1401,392),(1416,382),(1427,366),(1430,348),(1427,330),(1416,314),(1401,304),(1382,300),(1219,300),(1219,332)]
g['side-room']=[el('floor-L1',B,P(sr,True),'floor-side-room'),el('interiors',R,P(sr),'side-room-outline')]
ids={}
def num(m):
    i=m.group(1)
    if re.fullmatch(r'wall-t[0-9a-f]{5}(\.\d+)?',i): return m.group(0)
    if i.startswith('wall-tce75a-'): return 'id="wall-tce75a.%d"'%(1 if i.endswith('w') else 2)
    if i=='floor-16': return m.group(0)
    k='floor' if i.startswith('floor') or 'room-4' in i or i=='side-room-outline' else 'wall'
    ids[k]=ids.get(k,0)+1; print(i,f'{k}-{ids[k]}'); return f'id="{k}-{ids[k]}"'
for k in g: g[k]=[re.sub(r'(?<![-\w])id="([^"]+)"',num,e,count=1) for e in g[k]]
o=head+'\n'
for k,v in g.items(): o+=f'<g id="{k}" data-name="{k.replace("-"," ").title()}">\n'+'\n'.join(v)+'\n</g>\n'
open(F,'w').write(o+'</svg>\n')
