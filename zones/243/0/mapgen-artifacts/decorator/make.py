import re
A={}
def add(a,s): A.setdefault(a,[]).append(s)
def land(a,id,d,fill='building'): add(a,f'<path id="{id}" data-layer="landmarks" class="rm-f-{fill} rm-s-building" d="{d}"/>')
def bed(a,id,fill,line=None):
    if line is None:
        add(a,f'<path id="{id}" data-layer="decorations" class="rm-f-vegetation rm-s-decoration" d="{fill}"/>')
    else:
        add(a,f'<path id="{id}" data-layer="decorations" class="rm-f-vegetation" d="{fill}"/>')
        add(a,f'<path id="{id}-edge" data-layer="decorations" class="rm-s-decoration" d="{line}"/>')
def stairs(a,id,x0,y0,x1,y1,axis,n):
    for i in range(n):
        t=i/(n-1)
        if axis=='x':
            x=round(x0+(x1-x0)*t); d=(x,y0,x,y1)
        else:
            y=round(y0+(y1-y0)*t); d=(x0,y,x1,y)
        add(a,'<path id="%s-%d" data-layer="stairs" class="rm-s-stair" d="M%d,%d L%d,%d"/>'%((id,i+1)+d))
# gold
land('palace','palace.west','M949,547 L1001,547 L1001,552 Q988,568 988,584 Q988,600 1001,615 L965,615 L965,624 L949,624 Z')
land('palace','palace.east','M1099,547 L1047,547 L1047,552 Q1060,568 1060,584 Q1060,600 1047,615 L1083,615 L1083,624 L1099,624 Z')
land('palace','palace.middle','M1001,552 L1047,552 Q1060,568 1060,584 Q1060,600 1047,615 L1001,615 Q988,600 988,584 Q988,568 1001,552 Z')
land('hall','hall.west-room','M902,800 L947,800 L947,845 L902,845 Z')
land('hall','hall.east-room','M1101,790 L1146,790 L1146,842 L1101,842 Z')
land('auction-house','auction.counter','M752,1000 L784,1000 L784,1098 L752,1098 Z')
land('lifts','lifts.gold','M1155,1256 L1206,1256 L1206,1280 L1155,1280 Z')
add('auction-house','<path id="auction.step" data-layer="decorations" class="rm-s-decoration" d="M784,1001 A57,57 0 0 1 784,1097"/>')
# court beds
def m(d): return re.sub(r'(\d+),(\d+)',lambda k:f'{2048-int(k[1])},{k[2]}',d)
for n,d in [('nw','M988,619 L1007,619 L1007,638 L994,638 L988,632 Z'),('sw','M994,654 L1009,654 L1009,678 L988,678 L988,660 Z'),
 ('west','M971,619 L982,619 L982,632 L978,640 L978,653 L982,661 L982,680 L971,680 L971,660 L968,653 L968,640 L971,632 Z')]:
    bed('palace','court.bed-'+n,d); bed('palace','court.bed-'+{'nw':'ne','sw':'se','west':'east'}[n],m(d))
# plaza beds
Q='quadrangle'
bed(Q,'bed.north','M952,1086 L952,1076 Q952,1068 961,1068 L971,1068 L971,1086 Z','M950,1088 L950,1076 Q950,1066 961,1066 L973,1066')
bed(Q,'bed.north-east','M1157,1052 L1198,1052 L1198,1075 L1167,1075 Q1157,1075 1157,1064 Z','M1155,1050 L1155,1064 Q1155,1075 1167,1075 L1200,1075')
bed(Q,'bed.east','M1163,1114 L1155,1114 Q1142,1114 1142,1127 L1142,1176 L1163,1176 Z','M1165,1114 L1155,1114 Q1142,1114 1142,1127 L1142,1178')
bed(Q,'bed.south','M1052,1307 L1052,1303 Q1052,1283 1072,1283 L1102,1285 L1102,1307 Z','M1050,1309 L1050,1303 Q1052,1283 1072,1283 L1104,1283')
bed(Q,'bed.west','M876,1141 L896,1141 L896,1152 L886,1160 L886,1222 L896,1230 L896,1243 L876,1243 Z','M896,1139 L896,1152 L886,1160 L886,1222 L896,1230 L896,1245')
bed(Q,'bed.west-small','M921,1171 L917,1171 Q909,1171 909,1179 L909,1201 Q909,1209 917,1209 L921,1209 Z')
bed('auction-house','bed.auction','M838,984 L856,984 L856,1003 Z','M835,982 L858,1006')
# obelisk
land('lower-court','obelisk.plinth','M1014,1151 L1034,1151 L1038,1155 L1038,1175 L1034,1179 L1014,1179 L1010,1175 L1010,1155 Z','paper')
add('lower-court','<rect id="obelisk" data-layer="landmarks" class="rm-f-paper rm-s-building" x="1018" y="1159" width="12" height="12"/>')
# pillars
for i,(x,y,w,h) in enumerate([(902,611,20,26),(1126,611,20,26),(871,945,26,20),(831,1190,26,20),(962,1299,26,20),(1136,1292,20,26)],1):
    add('platforms',f'<rect id="pillar-{i}" data-layer="landmarks" data-unreached="1" class="rm-f-paper rm-s-building" x="{x}" y="{y}" width="{w}" height="{h}"/>')
stairs('auction-house','stair.street',860,1023,895,1064,'x',8)
stairs('auction-house','stair.upper',861,1068,883,1083,'x',5)
stairs('auction-house','stair.lower',860,1087,882,1102,'x',5)
stairs(Q,'stair.east',1063,1023,1099,1064,'x',8)
stairs(Q,'stair.west',909,1102,948,1138,'y',8)
stairs(Q,'stair.court',1014,1062,1035,1109,'y',10)
stairs('lifts','stair.lifts',1167,1103,1198,1177,'y',15)
stairs('lifts','stair.platform',1164,1218,1198,1228,'y',3)
stairs('palace','stair.door',1015,619,1033,627,'y',3)
s=open('decor.svg').read()
for a,l in A.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda k:k[1]+'\n'.join(l)+'\n',s); assert n==1,a
open('out/decor.svg','w').write(s)
