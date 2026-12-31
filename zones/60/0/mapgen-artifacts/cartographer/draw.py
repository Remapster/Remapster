import re
p='out/drawing.svg'; s=open(p).read()
s=s[:s.index('</defs>')+7]
def m(pts): return [(2048-x,y) for x,y in pts]
def d(pts,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
G={}
C={}
def g(a,i,layer,cls,path,x=''):
    k,r=i.split('-',1)
    if not re.fullmatch(r't[0-9a-f]{5}',r):
        k={'fence':'wall'}.get(k,k); C[k]=C.get(k,0)+1; i=f'{k}-{C[k]}'
    G.setdefault(a,[]).append(f'<path id="{i}" class="{cls}" data-layer="{layer}"{x} d="{path}"/>')
W='rm-s-wall_built';F='rm-f-floor_built';U=' data-unreached="1"'
bow=[(957,951),(939,951),(939,772),(950,749),(972,735),(998,717),(1010,693),(1016,663)]
house=[(998,862),(1010,850),(1038,850),(1050,862),(1050,967),(1040,974),(1008,974),(998,967)]
# foredeck
g('foredeck','floor-foredeck','floor-L0',F,d(bow+m(bow)[::-1]+[(1091,896),(1050,896),(1050,862),(1038,850),(1010,850),(998,862),(998,896),(957,896)],1))
g('foredeck','wall-x','walls',W,d([(957,1079),(957,896)]))
g('foredeck','wall-t19853','walls',W,d(bow+m(bow)[::-1]))
g('foredeck','ledge-ta3493','walls',W,d([(998,717),(1003,734),(1003,767),(1008,772),(1040,772),(1045,767),(1045,734),(1050,717)]))
g('foredeck','wall-x','walls',W,d([(1091,1079),(1091,896)]))
g('foredeck','wall-t42036','walls',W,d(house,1))
for i,q in(('west',[(957,896),(998,896),(998,1002),(957,1002)]),('east',m([(957,896),(998,896),(998,1002),(957,1002)]))):
    g('foredeck','floor-stairs-'+i,'floor-L0',F,d(q,1))
g('foredeck','ledge-t0d991','walls',W,d([(998,967),(998,996)]))
g('foredeck','ledge-teebb8','walls',W,d([(1050,967),(1050,996)]))
# main deck
md=[(998,1002),(998,967),(1008,974)]
lft=[(957,1002),(957,1079),(934,1118),(909,1118),(909,1168),(945,1168),(945,1157),(996,1157),(996,1105),(1008,1092)]
g('main-deck','floor-main-deck','floor-L0',F,d(md+m(md)[::-1]+m(lft)+lft[::-1],1))
mast=[(996,1157),(996,1105),(1008,1092)]
g('main-deck','wall-tae0f6','walls',W,d([(957,1079),(934,1118),(909,1118),(909,1168)]))
g('main-deck','wall-tfcba5','walls',W,d(m([(957,1079),(934,1118),(909,1118),(909,1476),(945,1476)])))
g('main-deck','wall-tb76c4','walls',W,d([(945,1168),(945,1157),(959,1157)]))
g('main-deck','wall-tc70dd','walls',W,d([(986,1157)]+mast+m(mast)[::-1]+[(1103,1157),(1103,1476)]))
g('main-deck','fence-west','walls',W,d([(909,1168),(945,1168)]))
g('main-deck','fence-east-a','walls',W,d([(1103,1168),(1119,1168)]))
g('main-deck','fence-east-b','walls',W,d([(1132,1168),(1139,1168)]))
sd=[(909,1168),(945,1168),(945,1476),(909,1476)]
g('side-decks','floor-side-west','floor-L0',F,d(sd,1))
g('side-decks','floor-side-east','floor-L0',F,d(m(sd),1))
g('side-decks','wall-x','walls',W,d([(909,1168),(909,1476),(945,1476),(945,1168)]),U)
# hold
east=[(986,1157),(986,1182),(1062,1182),(1062,1251),(1094,1251),(1094,1292),(1062,1292),(1062,1386),(1037,1386),(1037,1470)]
g('hold','floor-landing-n','floor-L0',F,d([(959,1157),(986,1157),(986,1182),(1062,1182),(1062,1233),(1031,1233),(1031,1208),(959,1208)],1))
g('hold','floor-hold','floor-L0',F,d([(959,1208),(1031,1208),(1031,1233),(1062,1233)]+east[3:7]+[(1062,1309),(1031,1309),(1031,1335),(959,1335)],1))
g('hold','floor-landing-s','floor-L0',F,d([(959,1335),(1031,1335),(1031,1309),(1062,1309),(1062,1386),(959,1386)],1))
g('hold','floor-gallery-n','floor-L1',F,d([(959,1208),(989,1208),(989,1221),(959,1221)],1))
g('hold','floor-gallery-s','floor-L1',F,d([(959,1322),(989,1322),(989,1335),(959,1335)],1))
g('hold','wall-t78c33','walls',W,d([(959,1157),(959,1386),(1011,1386),(1011,1470)]))
g('hold','wall-t358d4','walls',W,d(east))
g('hold','ledge-t71efa','walls',W,d([(959,1221),(989,1221),(989,1208),(1031,1208)]))
g('hold','ledge-tc2595','walls',W,d([(959,1322),(989,1322),(989,1335),(1031,1335)]))
g('hold','ledge-t0b855','walls',W,d([(992,1233),(1062,1233)]))
g('hold','ledge-hold-s','walls',W,d([(992,1309),(1062,1309)]))
g('hold','ledge-tf3d29','walls',W,d([(987,1361),(1062,1361)]))
g('hold','wall-tcaeb2','walls-hidden',W,d([(959,1194),(987,1194),(987,1208)]))
g('hold','wall-t15f3f','walls-hidden',W,d([(959,1348),(987,1348),(987,1335)]))
# cabin
cab=[(1037,1470),(1076,1470),(1076,1546),(1082,1546),(1094,1571),(1094,1610),(1064,1626),(1042,1631)]
cab=cab+m(cab)[::-1]
g('stern-cabin','floor-corridor','floor-L0',F,d([(1011,1386),(1037,1386),(1037,1470),(1011,1470)],1))
g('stern-cabin','floor-cabin','floor-L0',F,d(cab,1))
g('stern-cabin','wall-t04d50','walls',W,d(cab))
N={'foredeck':'Foredeck','main-deck':'Main Deck','side-decks':'Side Decks','hold':'Hold','stern-cabin':'Stern Cabin'}
for a,n in N.items(): s+=f'\n<g id="{a}" data-name="{n}">\n'+'\n'.join(G[a])+'\n</g>'
open(p,'w').write(s+'\n</svg>\n')
