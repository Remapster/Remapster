import re
P=lambda s:s.split()
exN,exS='549,996','584,1042'
W=[ # chain in order, each piece starts where the last one ends
('tunnel','wall-tfb4b1',P(exN+' 572,991 597,952')),
('tunnel','auto',P('597,952 623,943 698,940 717,924 742,911 766,886 783,853 781,770 787,735')),
('antechamber','auto',P('787,735 769,699 724,672 708,650 714,621 707,588 717,566 739,544 763,506 795,486 877,490 894,497 931,538')),
('antechamber','wall-t9beab',P('931,538 940,556 940,583 946,588 1006,588 1012,582 1012,564 1019,558')),
('corridor','auto',P('1019,558 1101,565 1174,577 1248,628 1293,637 1312,649 1338,652')),
('chamber','auto',P('1338,652 1390,630 1442,633 1473,648 1556,738 1577,779 1577,823 1556,870')),
('south-east-corridor','auto',P('1556,870 1559,896 1572,917 1581,962 1631,1034 1644,1109 1648,1184')),
('south-east-corridor','auto',P('1648,1184 1553,1184')),
('south-east-corridor','auto',P('1553,1184 1556,1140 1552,1099 1527,1011 1488,956')),
('chamber','auto',P('1488,956 1463,953 1425,970 1370,966 1343,952 1260,862 1238,817 1238,783 1255,745 1254,722')),
('corridor','auto',P('1254,722 1199,682 1123,660 1077,650 1018,658')),
('antechamber','wall-t4f54e',P('1018,658 1012,652 1012,636 1006,630 946,630 940,636 939,660 932,670 899,681 869,717')),
('tunnel','auto',P('869,717 881,765 884,803 864,861')),
('tunnel','wall-t9ed4c',P('864,861 835,871 829,912')),
('tunnel','wall-t68ef7',P('829,912 816,937 794,967')),
('tunnel','auto',P('794,967 763,975 736,1012 700,1035 619,1037 '+exS)),
]
H=[('auto','1521,787 1509,778 1504,765 1506,747 1513,738 1531,741 1541,764 1540,781'),
('auto','1308,777 1296,787 1280,786 1273,760 1281,746 1303,741 1311,760'),
('auto','1382,701 1352,701 1347,690 1349,677 1368,667 1388,667 1395,677 1393,692'),
('wall-t5d23b','1422,690 1422,674 1442,665 1459,672 1468,685 1464,699 1433,701'),
('auto','1282,816 1295,813 1307,822 1312,844 1306,861 1292,862 1276,842 1275,824'),
('auto','1515,816 1531,813 1541,822 1537,851 1523,862 1511,860 1504,844 1507,826'),
('wall-t0ba2f','1374,935 1355,927 1349,914 1363,897 1385,900 1393,912 1389,926'),
('auto','1423,913 1437,898 1458,898 1468,912 1462,927 1442,935 1425,922')]
# floor pieces: split only at the exit; one piece for the whole level
ring=[]
for _,_,p in W: ring+= p if not ring or ring[-1]!=p[0] else p[1:]
d='M'+' L'.join(ring)+' Z'
for _,h in H: d+=' M'+' L'.join(h.split())+' Z'
ctx=P(exN+' 530,998 503,1009 472,1034 467,1058 523,1100 541,1069 '+exS)
names=[('tunnel','Tunnel'),('antechamber','Antechamber'),('corridor','Corridor'),('chamber','Chamber'),('south-east-corridor','South-East Corridor')]
n=0;G={a:[] for a,_ in names}
G['tunnel'].append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>')
G['tunnel'].append(f'<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="M{" L".join(ctx)} Z"/>')
def nid(i):
    global n
    if i!='auto': return i
    n+=1; return f'wall-{n}'
for a,i,p in W: G[a].append(f'<path id="{nid(i)}" class="rm-s-wall" data-layer="walls" d="M{" L".join(p)}"/>')
for i,h in H: G['chamber'].append(f'<path id="{nid(i)}" class="rm-s-wall" data-layer="walls" d="M{" L".join(h.split())} Z"/>')
t=open('drawing.svg').read()
b=''.join(f'<g id="{a}" data-name="{N}">\n'+'\n'.join(G[a])+'\n</g>\n' for a,N in names)
open('out/drawing.svg','w').write(t.replace('</svg>',b+'</svg>'))
