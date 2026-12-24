import re
d=open('drawing.svg').read()
P={m[0]:m[1] for m in re.findall(r'id="([^"]+)"[^>]*? d="([^"]+)"',d)}
pts=lambda i:re.findall(r'-?\d+,-?\d+',P[i])
ncoast=pts('wall-tc15c5'); south=pts('wall-t5ca2f'); east=pts('wall-1')
cw=pts('wall-t14cca'); cw=cw[cw.index('1236,1054'):]        # cave, east side, going south
cv=pts('wall-tbadb1'); cv=cv[cv.index('1196,1077'):][::-1]   # cave, west side, going north
north='M'+' L'.join(ncoast)+' L2048,520 L2048,0 L560,0 Z'
sea=south+[]
s='M'+' L'.join(['300,0','288,200']+south+['1196,1077']+cv[::-1]+cw[::-1]+east+['2048,720','2048,2048','0,2048','0,0'])+' Z'
holes=' '.join(P[f'wall-{i}'] for i in range(2,14))
W='data-layer="water" class="rm-f-water"'
L='data-layer="landmarks"'
g={k:[] for k in ('snow-fields','coast','plateaus','west-cave','south-cave','tower')}
g['coast']+=[f'<path id="water.sea-north" {W} d="{north}"/>',f'<path id="water.sea-south" {W} fill-rule="evenodd" d="{s} {holes}"/>']
g['snow-fields'].append(f'<path id="water.pit" {W} d="{P["ledge-t20ba0"]}"/>')
B='class="rm-f-paper rm-s-building"'; C='class="rm-f-paper rm-s-detail"'
def c(area,i,p,bands=()):
    g[area].append(f'<path id="{i}" {L} {C} d="{p}"/>')
    for n,b in enumerate(bands,1): g[area].append(f'<path id="{i}-band-{n}" {L} class="rm-s-detail" d="{b}"/>')
# great wall in two halves, the doorway between them open
g['tower']+=[
f'<path id="great-wall-north" {L} {B} d="M806,688 L814,688 L814,728 L818,735 L828,738 L833,743 L850,746 L833,749 L828,754 L818,757 L817,759 L806,759 Z"/>',
f'<path id="great-wall-south" {L} {B} d="M806,777 L817,777 L818,780 L828,782 L833,787 L850,790 L833,793 L828,798 L818,801 L814,808 L814,847 L806,844 Z"/>',
f'<circle id="delkfutts-tower" {L} {B} cx="731" cy="768" r="43"/>',
f'<circle id="delkfutts-tower-ring" {L} class="rm-s-building" cx="731" cy="768" r="28"/>',
f'<path id="delkfutts-tower-core" {L} class="rm-s-detail" d="M722,756 Q731,759 740,756 Q743,759 740,768 Q743,777 740,780 Q731,777 722,780 Q719,777 722,768 Q719,759 722,756 Z"/>']
for n,q in dict(n='M731,742 L734,748 L731,755 L728,748 Z',e='M757,768 L751,771 L744,768 L751,765 Z',s='M731,794 L728,788 L731,781 L734,788 Z',w='M705,768 L711,765 L718,768 L711,771 Z').items():
    g['tower'].append(f'<path id="delkfutts-tower-spire-{n}" {L} class="rm-s-detail" d="{q}"/>')
c('snow-fields','conduit-field','M855,816 Q865,815 872,822 Q880,828 888,829 Q898,829 905,836 Q911,839 919,840 Q928,842 938,850 Q927,850 920,845 Q913,840 905,839 Q894,840 888,833 Q880,829 870,828 Q861,825 855,816 Z')
c('snow-fields','conduit-east','M1093,960 Q1103,964 1108,971 Q1114,976 1122,980 Q1130,984 1134,991 Q1138,997 1148,1003 Q1137,1003 1130,996 Q1127,990 1120,983 Q1112,978 1104,976 Q1097,971 1093,960 Z')
c('coast','conduit-coast','M1127,1107 L1137,1107 Q1134,1120 1138,1136 Q1138,1144 1132,1155 Q1131,1161 1131,1168 Q1127,1183 1131,1198 L1121,1198 Q1125,1183 1121,1168 Q1121,1160 1127,1152 Q1130,1145 1127,1136 Q1130,1120 1127,1107 Z',('M1127,1136 L1138,1136','M1121,1168 L1131,1168'))
c('coast','conduit-corner','M1234,1041 L1239,1039 L1248,1050 L1239,1056 Z')
c('south-cave','conduit-cave-north','M1200,1149 L1208,1155 L1200,1161 Q1188,1172 1181,1186 Q1178,1194 1176,1202 Q1172,1212 1163,1218 Q1160,1226 1158,1236 L1149,1230 Q1159,1222 1164,1210 Q1167,1201 1174,1194 Q1175,1182 1179,1171 Q1190,1165 1196,1159 Z')
c('south-cave','conduit-cave-south','M1145,1296 L1155,1296 Q1154,1310 1160,1320 Q1162,1332 1158,1344 L1162,1358 L1151,1358 L1154,1344 Q1149,1328 1151,1314 Q1149,1304 1145,1296 Z')
c('west-cave','conduit-west-cave','M583,723 L577,732 Q590,736 597,738 Q606,747 616,749 Q628,752 637,759 L642,750 Q631,743 621,743 Q613,734 606,732 Q595,731 583,723 Z')
o=open('decor.svg').read()
for k,v in g.items():
    o=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+''.join(x+'\n' for x in v),o)
open('out/decor.svg','w').write(o)
