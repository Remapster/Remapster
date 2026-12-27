import subprocess,re
src=open('scratch/decor.start.svg').read()
G={}
def add(a,s): G.setdefault(a,[]).append(s)
west="576,702 598,707 617,714 639,716 653,715 678,719 690,719 712,717 727,720 749,732 763,738 782,747 806,766 815,780 818,793 805,839 800,870 803,904 807,921 819,934 832,936 844,939 861,929".split()
quay="861,819 880,819 880,832 938,832 938,781 956,781 956,832 971,832".split()
east="991,819 1005,810 1022,805 1029,796 1039,791 1051,780 1059,767 1075,766 1101,769 1121,769 1128,766 1139,755 1147,737 1153,730 1164,721 1189,712 1202,711 1215,701 1229,679 1237,666 1252,662 1267,653 1280,650 1293,640 1300,627 1322,620 1344,627".split()
W_EXT="0,0 0,704 540,704".split(); E_EXT="1352,650 1352,704 2048,704 2048,0".split()
rocks=["754,701 758,696 766,695 770,700 768,708 761,711 755,708","755,725 760,720 766,722 767,729 761,733 756,731","1117,731 1125,726 1133,726 1137,732 1136,739 1130,744 1122,743 1117,738","1101,750 1105,745 1112,745 1116,750 1112,756 1105,756"]
d=lambda p:'M'+' L'.join(p)+' Z'
add('coast','<path id="water.pamtam-straits" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%' '.join([d(W_EXT+west+quay+east+E_EXT)]+[d(r.split()) for r in rocks]))
C='data-layer="landmarks" class="rm-f-building rm-s-building"'
P='data-layer="landmarks" class="rm-f-paper rm-s-building"'
# huts: local u = along the hut from its porch side, w = across; both axes on the map's
def hut(area,id,f,door):
    # f maps (u,w)->(x,y); door = w of the porch's middle
    L=lambda pts:' '.join(('%s%d,%d'%(c,*f(u,w)) if c else '%d,%d'%f(u,w)) for c,u,w in pts)
    a,b=door-14,door+14
    add(area,'<path id="hut.%s.porch" %s d="%s Z"/>'%(id,C,L([('M',0,a),('L',-7,a),('Q',-13,a),('',-13,a+7),('L',-13,b-7),('Q',-13,b),('',-7,b),('L',0,b)])))
    add(area,'<path id="hut.%s" %s d="%s Z"/>'%(id,C,L([('M',0,0),('L',72,0),('L',72,11),('Q',78,13),('',78,25),('Q',78,37),('',72,39),('L',72,50),('L',0,50)])))
    for n,u in((1,14),(2,58)):
        x,y=f(u,25); add(area,'<circle id="hut.%s.chimney%d" data-layer="landmarks" class="rm-f-building rm-s-decoration" cx="%d" cy="%d" r="3"/>'%(id,n,x,y))
hut('northeast-platform','celodehki',lambda u,w:(1100+u,916+w),28)
hut('northeast-platform','mp-market',lambda u,w:(1100+u,976+w),26)
hut('east-platform','wahcondalo',lambda u,w:(1227+u,1165+w),27)
hut('middle-platform','posbei',lambda u,w:(947+w,1137+u),24)
hut('middle-platform','ryuhkowa',lambda u,w:(1025+w,1137+u),27)
hut('south-platform','mihgo',lambda u,w:(1037+w,1342+u),23)
hut('south-platform','pakhroib',lambda u,w:(1115+w,1342+u),26)
def circ(a,id,x,y,r,c=P,cl=None): add(a,'<circle id="%s" %s cx="%d" cy="%d" r="%d"/>'%(id,c,x,y,r))
I='data-layer="landmarks" class="rm-f-building rm-s-decoration"'
circ('auction','hut.auction',580,894,17,C); circ('auction','hut.auction.top',580,894,9,I)
circ('village-gate','hut.gate',763,1131,17,C); circ('village-gate','hut.gate.top',763,1131,9,I)
circ('village-gate','gate.lookout',780,1156,7)
for i,y in enumerate((928,953,979)): circ('auction','stall.auction%d'%(i+1),576,y,6)
circ('quay','stall.quay',892,843,6); circ('middle-platform','stall.middle',1011,1098,6); circ('south-platform','stall.south',1098,1307,6)
add('quay','<ellipse id="house.agency" %s cx="928" cy="875" rx="17" ry="21"/>'%C)
circ('quay','house.agency.top',928,883,9,I)
# a post at each end, a short stub of the beam at each, open between
def gate(id,x0,x1,y):
    post=lambda x:'M%s,%d a2.5,2.5 0 1 0 5,0 a2.5,2.5 0 1 0 -5,0 Z'%(x-2.5,y)
    add('quay','<path id="%s" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="%s M%s,%d L%s,%d M%s,%d L%s,%d %s"/>'%(id,post(x0),x0+2.5,y,x0+6,y,x1-6,y,x1-2.5,y,post(x1)))
gate('quay.gate-west',888,912,896)
gate('quay.gate-east',944,966,857)
add('south-platform','<rect id="basin.south" data-layer="decorations" class="rm-f-paper rm-s-decoration" x="1095" y="1410" width="12" height="8"/>')
for i,y in enumerate(range(960,1021,6)): add('quay','<path id="stair.quay%d" data-layer="stairs" class="rm-s-stair" d="M861,%d L880,%d"/>'%(i+1,y,y))
for i,y in enumerate((1144,1148)): add('east-platform','<path id="stair.landing%d" data-layer="stairs" class="rm-s-stair" d="M1197,%d L1210,%d"/>'%(i+1,y,y))
for a,s in G.items(): src,n=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(s)+'\n',src); assert n==1,a
open('out/decor.svg','w').write(src)
