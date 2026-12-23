import re,json
p='out/decor.svg'; s=open(p).read()
def add(g,els):
    global s
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%g, lambda m:m.group(1)+els.strip()+'\n', s, count=1)
bay=("M843,1231 L839,1241 L822,1256 L794,1256 L796,1293 L795,1306 L799,1318 L799,1332 L794,1346 L793,1376 L796,1396 L796,1435 L798,1460 L796,1500 L803,1540 L801,1559 L794,1574 L794,1600 L806,1604 L832,1600 L883,1592 L909,1592 L920,1606 L947,1634 L960,1640 L986,1634 L1037,1638 L1088,1641 L1110,1622 L1139,1607 L1165,1606 L1190,1598 L1229,1600 L1229,1574 L1220,1540 L1227,1500 L1224,1456 L1226,1396 L1224,1385 L1229,1358 L1226,1340 L1220,1318 L1229,1294 L1229,1274 L1216,1272 L1205,1267 L1198,1256 L1196,1243 L1192,1238 L1184,1234 L1164,1219 "
"L1139,1219 L1107,1218 L1087,1216 L1019,1216 L1012,1210 L1012,1161 L998,1157 L986,1157 L979,1159 L975,1166 L975,1190 L972,1206 L960,1207 L961,1223 L957,1231 L947,1240 L926,1240 L908,1231 L847,1231 Z")
add('coast',f'<path id="water.bay" data-layer="water" class="rm-f-water_city" d="{bay}"/>')
add('main-gate','<path id="gate.main" data-layer="landmarks" class="rm-s-building" d="M1002,908 L1016,908 M1032,908 L1046,908"/>')
add('tent','''<path id="tent.roof" data-layer="landmarks" class="rm-s-building rm-f-building" d="M1137,1143 L1165,1143 L1175,1149 L1175,1165 L1165,1170 L1137,1170 L1127,1165 L1127,1149 Z"/>
<path id="tent.canopy" data-layer="landmarks" class="rm-s-building" d="M1137,1143 L1137,1170 M1165,1143 L1165,1170"/>''')
add('quay','''<path id="boat.hull" data-layer="landmarks" class="rm-s-building rm-f-paper" d="M982,1174 L990,1174 L993,1178 L993,1198 L989,1204 L983,1204 L979,1198 L979,1178 Z"/>
<path id="boat.awning" data-layer="landmarks" class="rm-s-decoration" d="M979,1187 L993,1187 M979,1198 L993,1198"/>
<path id="rowboats" data-layer="decorations" class="rm-s-decoration" d="M1016,1188 Q1025,1182 1034,1188 Q1025,1194 1016,1188 Z M1016,1197 Q1025,1191 1034,1197 Q1025,1203 1016,1197 Z M1016,1206 Q1025,1200 1034,1206 Q1025,1212 1016,1206 Z"/>''')
add('room-491','<path id="inn.counter" data-layer="decorations" class="rm-s-detail" d="M1072,1061 L1092,1061 L1092,1051"/>')
open(p,'w').write(s)
d=json.load(open('out/labels.json'))
def L(id,ty,a,t,xy,pr,pts=None,room=None,wrap=None,extra=''):
    e=dict(id=id,type=ty,anchor={'map':a},label=dict(text=t,offset=[xy[0]-a[0],xy[1]-a[1]],align='left',valign='middle'))
    if wrap:e['label']['wrap']=wrap
    if room:e['room']=room
    if pts:e['leader']=dict(points=[[x-a[0],y-a[1]] for x,y in pts],shape='elbow',start='dot')
    e['note']=f'gamemap: printed at {pr}'+extra
    d['labels'].append(e)
C=390
col='; moved sideways to one column with the other names on this side'
L('shop.goldsmiths','building',[910,1048],"Goldsmiths' Guild Salesroom",(C,896),'(622, 838), on two lines as here',[(758,896)],488,300,'; below the grid line')
L('shop.orlando','building',[922,1100],"Orlando's Antiques",(C,1020),'(466, 1002), on two lines',[(690,1020)],490,None,'; on one line, as there is room')
L('house.governor','building',[785,1177],"Governor's House",(C,1118),'(369, 1118)',[(726,1118)],487,None,col)
L('shop.blacksmiths','building',[830,1184],"Blacksmiths' Guild Salesroom",(C,1270),'(466, 1287), on two lines as here',[(744,1270)],489,300,col)
L('warehouse','building',[872,1184],"Warehouse",(C,1450),'(504, 1450)',[(716,1450)])
L('inn.sailors_stay','building',[1092,1012],"Sailors' Stay",(1330,934),'(1480, 934)',[(1170,934)],491)
L('tent.sea_travel','building',[1151,1156],"Sea Travel Agency",(1310,1254),'(1500, 1254)',[(1249,1254)])
L('gate.main_gate','place',[1048,908],"Main Gate",(1094,882),'(1203, 882)')
json.dump(d,open('out/labels.json','w'),indent=1)
