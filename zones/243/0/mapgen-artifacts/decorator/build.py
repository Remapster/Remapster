import re,json
G={}
def a(g,i,layer,cls,d): G.setdefault(g,[]).append(f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"/>')
gold='rm-f-building'; line='rm-s-building'; bed='rm-f-vegetation'; bl='rm-s-decoration'
def fill(g,i,d): a(g,i,'landmarks',gold,d)
def rect(x0,y0,x1,y1): return f'M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z'
def garden(g,i,d):
    a(g,i+'.green','decorations',bed,d); a(g,i,'decorations',bl,d)
# palace: every fill stays off the walls and room outlines
fill('palace','palace.hall',rect(1006,559,1045,612))
fill('palace','palace.west','M952,555 L1000,555 L1000,552.5 L952,552.5 Z'.replace('552.5','555') if 0 else 'M952,555 L965.5,555 L965.5,611.5 L1000,611.5 L1000,612 L962,612 L962,621 L952,621 Z')
fill('palace','palace.east','M1096,555 L1051,555 L1051,555.5 L1079.5,555.5 L1079.5,607.5 L1051,607.5 L1051,612 L1086,612 L1086,621 L1096,621 Z')
fill('room-441','room441.fill',rect(970.5,556.5,1000,606.5))
fill('room-440','room440.fill',rect(1051,560.5,1074.5,602.5))
fill('room-438','room438.fill','M917.5,802.5 L941.5,802.5 L941.5,842.5 L904.5,842.5 L904.5,815.5 L917.5,815.5 Z')
fill('room-439','room439.fill',rect(1107,786.5,1143.5,839.5))
# palace court
def mir(d): return re.sub(r'([\d.]+),',lambda m:f'{2048-float(m[1]):g},',d)
for n,d in (('north','M987,619 L1009,619 L1009,638 L993,638 L987,632 Z'),
            ('south','M987,660 L993,654 L1009,654 L1009,679 L987,679 Z'),
            ('outer','M972,619 L983,619 L983,629 L977,640 L977,653 L983,664 L983,681 L972,681 Z')):
    garden('palace-court',f'court.bed.{n}-west',d); garden('palace-court',f'court.bed.{n}-east',mir(d))
# auction house
fill('auction-house','ah.house',rect(754.5,1012.5,771.5,1086.5))
a('auction-house','ah.back','landmarks',line,'M752,1012 L752,1087')
fr='M776.5,1012 L784,1014 L788,1032 L790,1050 L788,1067 L784,1085 L776.5,1087'
fill('auction-house','ah.counter',fr+' Z'); a('auction-house','ah.front','landmarks',line,fr)
a('auction-house','ah.step','decorations',bl,'M778,992 A33,57 0 0 1 778,1106')
garden('auction-house','ah.bed','M839,987 L853,987 L853,1001 Z')
# plaza beds
garden('plaza','bed.north-west','M968,1068 L968,1083 L953,1083 L953,1076 Q953,1068 961,1068 Z')
garden('plaza','bed.north-east','M1157,1054 L1195,1054 L1195,1071 L1168,1071 Q1157,1071 1157,1060 Z')
garden('plaza','bed.east','M1160,1119 L1160,1171 L1144,1171 L1144,1130 Q1144,1119 1154,1119 Z')
garden('plaza','bed.south','M1099,1285 L1099,1304 L1055,1304 Q1055,1285 1074,1285 Z')
garden('plaza','bed.west','M879,1144 L891,1144 L891,1151 L885,1160 L885,1221 L891,1231 L891,1239 L879,1239 Z')
garden('plaza','bed.island','M919,1172 L919,1208 Q909,1208 909,1198 L909,1182 Q909,1172 919,1172 Z')
# basin with its stone block
o='M1013,1151 L1035,1151 L1038,1154 L1038,1176 L1035,1179 L1013,1179 L1010,1176 L1010,1154 Z'
a('quadrangle','basin','landmarks',line,o)
a('quadrangle','basin.stone','landmarks',bl,rect(1017,1160,1031,1170))
# lifts
fill('residential','lifts.fill',rect(1158,1268,1203,1277.5))
a('residential','lifts.front','landmarks',line,'M1158,1266 L1203,1266')
for k,x in (('west',1168),('east',1184)): a('residential','lift.pad.'+k,'decorations',bl,rect(x,1251,x+9,1262))
s=open('decor.svg').read()
for g,v in G.items():
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(v)+'\n',s); assert n==1,g
open('out/decor.svg','w').write(s)

L=json.load(open('out/labels.json'))
ex=[l for l in L['labels'] if l['type']=='exit']
for e in ex:
    if 'z6r0' in e['id']:
        e['anchor']['map']=[1024,1375.08]; e['arrow']={'angle':90.0,'gap':-35,'length':70}; e['label']['offset']=[0,55]; 
        e['note']='exits.json; gamemap: printed at (1024, 1450), arrow in the exit passage'
    else:
        e['arrow']={'angle':90.0,'gap':6,'length':40}; e['label']['offset']=[20,67]
        e['note']="exits.json; gamemap: printed at (1656, 1450) with a leader. Kept close under the lifts, as F008 asked; ring lines run behind it"
def lab(i,t,text,anchor,off,align,note,**k):
    return {'id':i,'type':t,'anchor':{'map':anchor},'label':{'text':text,'offset':off,'align':align,**k.pop('label',{})},'note':note,**k}
def at(anchor,x,y): return [round(x-anchor[0],1),round(y-anchor[1],1)]
w={'wrap':260,'valign':'middle'}
N=[lab('palace','building','Grand Duke Palace',[1024,585],[0,-167],'center','gamemap: printed at (1022, 452); moved up off the grid line y 448',label={'valign':'middle'}),
 lab('quadrangle','place','Quadrangle',[1020,1042],[0,0],'center','gamemap: printed at (1018, 1087), across walls and the grid line y 1088; moved up to the open paving just north',label={'valign':'middle'})]
A=[800,1055]
N.append(lab('auction-house','building','Upper\nAuction House',A,at(A,455,896),'right','gamemap: printed at (427, 888); moved west so that it stays off the great ring',label=w,leader={'points':[at(A,590,896)],'shape':'straight','start':'dot'}))
for i,r,t,A,x,y,al,b,n in (
 ('embassy.sandoria',433,"Embassy of\nSan d'Oria",[930.4,1183.9],517,1408,'right',[565,1408],'gamemap: printed at (392, 1413)'),
 ('embassy.bastok',431,'Embassy of Bastok',[1018,1256],572,1536,'right',[615,1536],'gamemap: printed at (487, 1608), across the grid line y 1600; moved up into its row'),
 ('embassy.windurst',435,'Embassy of Windurst',[1120.9,1139.2],1582,1280,'left',[1545,1280],'gamemap: printed at (1707, 1270)')):
    N.append(lab(i,'building',t,A,at(A,x,y),al,n,room=r,label=w,leader={'points':[at(A,*b)],'shape':'straight','start':'dot'}))
L['labels']=ex+N
json.dump(L,open('out/labels.json','w'),indent=1)
