import re,math,subprocess
D=open('drawing.svg').read()
def wall(n):
    d=re.search(r'id="wall-%d"[^>]* d="([^"]+)"'%n,D).group(1)
    return [tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
def seg(n,a,b):
    w=wall(n); f=lambda q:min(range(len(w)),key=lambda i:math.dist(w[i],q))
    i,j=f(a),f(b)
    return w[i:j+1] if i<=j else w[j:i+1][::-1]
def area(p): return sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))/2
S=lambda n:wall(n)
main=S(109)+seg(29,(873,915),(969,1068))+S(110)+seg(34,(969,1108),(1239,1205))+S(111)+seg(39,(1267,1079),(1516,1079))+S(112)+seg(44,(1592,843),(1623,756))+S(113)+[(1636,300),(1700,190),(1790,80),(1850,0),(800,0),(780,200),(765,340)]
voz=S(90)+S(81)+S(89)+S(85)[::-1]
west=S(103); south=S(108)+S(106)
se=S(119)+[(712,2000),(716,2048),(2048,2048),(2048,1400),(1996,1290)]
sw=S(120); w=[(0,1630)]+S(121)+[(0,1735)]
ds=['M0,0 L2048,0 L2048,2048 L0,2048 Z']
print({k:round(area(v)) for k,v in dict(main=main,voz=voz,west=west,south=south,se=se,sw=sw,w=w).items()})
for p in (main,voz,west,south,se,sw,w):
    q=[]
    for x in p:
        x=(round(x[0]),round(x[1]))
        if not q or q[-1]!=x:q.append(x)
    if area(q)>0:q=q[::-1]
    ds.append('M'+' L'.join('%d,%d'%x for x in q)+' Z')
water='<path id="water.sicklemoon-straits" class="rm-f-water" data-layer="water" d="%s"/>'%' '.join(ds)
def smooth(p,n=4):
    o=[]; P=[p[0]]+p+[p[-1]]
    for i in range(1,len(P)-2):
        a,b,c,e=P[i-1:i+3]
        for k in range(n):
            t=k/n
            o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-e[j])*t*t+(3*b[j]-a[j]-3*c[j]+e[j])*t**3) for j in(0,1)))
    return o+[p[-1]]
def stroke(p,wd,a=0,b=0):
    # brush: half width wd/2 in the middle; a,b = share of the width kept at each end
    s=smooth(p); L=[0]
    for i in range(1,len(s)):L.append(L[-1]+math.dist(s[i-1],s[i]))
    l,r=[],[]
    for i,(x,y) in enumerate(s):
        u,v=s[max(i-1,0)],s[min(i+1,len(s)-1)]
        h=math.dist(u,v) or 1; nx,ny=-(v[1]-u[1])/h,(v[0]-u[0])/h
        t=L[i]/L[-1]; k=min(1,a+(1-a)*t/.35,b+(1-b)*(1-t)/.45)
        k=max(.12,k)*wd/2
        l.append((x+nx*k,y+ny*k)); r.append((x-nx*k,y-ny*k))
    return 'M'+' L'.join('%.1f,%.1f'%q for q in l+r[::-1])+' Z'
def P(s): return [tuple(map(float,q.split(','))) for q in s.split()]
def make(name,off,z,outer,inner,facets,wo,wi):
    T=lambda s:[(off[0]+x/z,off[1]+y/z) for x,y in P(s)]
    f=' '.join('M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in smooth(T(s),3))+' Z' for s in facets)
    o=' '.join(stroke(T(s),wo,a,b) for s,a,b in outer)
    i=' '.join(stroke(T(s),wi,a,b) for s,a,b in inner)
    return ['<path id="%s.faces" class="rm-f-rock" data-layer="landmarks" d="%s"/>'%(name,f),
            '<path id="%s.lines" class="rm-f-ink_deco" data-layer="landmarks" d="%s"/>'%(name,i),
            '<path id="%s.outline" class="rm-f-ink_deco" data-layer="landmarks" d="%s"/>'%(name,o)]
big=make('volcano.zazalda',(760,360),3,[
 ('905,100 870,180 835,250 790,320 740,405',.7,.4),
 ('905,100 930,114 950,108 1000,92 1040,110 1060,112 1082,100',.7,.7),
 ('1082,100 1110,150 1150,195 1180,250 1195,310 1230,370 1270,420',.7,.4),
 ('707,365 690,420 665,500 640,550 600,590 560,660 520,715 470,780',.5,.2),
 ('1285,370 1310,440 1345,520 1390,570 1430,630 1480,700 1550,810',.5,.1),
 ('100,775 180,670 255,650 330,700 400,755 495,800',0,.2),
 ('385,885 440,848 500,800 605,740 650,810 740,865 780,920 830,950 880,1005',0,0),
 ('1220,945 1270,880 1300,780 1330,738 1400,795 1460,840 1530,880 1545,925',0,0),
 ('1480,700 1530,660 1590,590 1635,565 1680,568 1710,620 1760,690 1795,680 1850,720 1875,770 1910,815',.3,0)],
 [('707,365 740,405 780,460 825,500 838,560 825,640 818,720',.6,0),
 ('1285,370 1275,420 1235,430 1215,480 1195,540 1185,610',.5,0),
 ('1005,375 940,400 890,425 870,500 850,580 820,700',.4,0),
 ('1005,375 1040,410 1080,470 1110,520 1180,555',.4,.1),
 ('1120,295 1085,330 1050,350 1030,385',.4,.2),
 ('1120,295 1150,360 1175,430 1205,490',.4,.1),
 ('1040,110 1045,160 1055,210 1035,240',.5,0),
 ('840,265 880,270 920,240 955,215 990,265',.4,0),
 ('600,970 660,940 715,918 775,935',0,.3),
 ('1540,830 1590,760 1610,690 1650,655 1700,685 1760,740',.1,0),
 ('1540,850 1610,880 1640,920 1670,960',.2,0)],
 ['905,104 870,185 840,255 880,268 920,238 950,214 965,150 950,110',
  '700,400 665,505 600,595 520,718 600,738 650,805 700,830 730,760 760,640 735,480',
  '1000,380 890,428 852,580 822,715 900,800 960,900 1060,960 1130,860 1040,740 1000,560',
  '1120,300 1050,352 1035,388 1110,518 1175,550 1160,440',
  '1232,435 1190,560 1200,650 1290,745 1370,755 1330,640 1270,540',
  '255,652 180,672 110,775 200,790 270,860 300,800 250,730',
  '600,745 500,805 400,872 470,880 530,882 590,870 610,820',
  '1325,742 1300,785 1245,920 1330,900 1400,940 1400,850',
  '1650,658 1610,692 1590,762 1545,830 1610,875 1680,900 1710,780'],4.5,3)
small=make('volcano.vozold',(320,800),4,[
 ('670,160 640,220 600,290 570,340 530,395',.7,.4),
 ('670,160 700,167 740,150 790,172 825,160',.7,.7),
 ('825,160 860,230 900,310 945,385 985,380 1010,440 1060,520 1110,590 1150,665 1230,710 1345,775',.7,0),
 ('515,365 480,450 430,520 380,590 330,625',.5,.1),
 ('75,790 150,730 220,640 260,605 310,640 380,695 440,700 480,660 540,640 575,685',0,0)],
 [('515,365 530,410 590,465 612,510',.5,0),
 ('765,350 755,375 700,385 650,420 620,480 600,590',.3,0),
 ('760,378 800,440 840,495',.4,0),
 ('840,300 860,370 915,430 890,510 858,545',.2,0)],
 ['665,170 600,295 545,372 585,376 640,368 690,335 700,280',
  '920,440 890,515 868,560 895,640 940,685 1000,690 995,580'],4,2.8)
turrets=['<circle id="turret-%d" class="rm-f-paper rm-s-decoration" data-layer="decorations" cx="%s" cy="%s" r="4"/>'%(i+1,x,y) for i,(x,y) in enumerate([(928,967),(1000,1024),(1094,960),(1152,1017)])]
def dec_arrow(i,a,b,long,wide,notch):
    n=math.dist(a,b); ux,uy=(b[0]-a[0])/n,(b[1]-a[1])/n
    at=lambda k,s:'%.1f,%.1f'%(b[0]-ux*k-uy*s,b[1]-uy*k+ux*s)
    q=[at(n,-1),at(long-notch,-1),at(long,-wide/2),at(0,0),at(long,wide/2),at(long-notch,1),at(n,1)]
    return '<path id="%s" class="rm-f-label" data-layer="decorations" d="M%s Z"/>'%(i,' L'.join(q))
hut=lambda n,x,y:'<circle id="hut-%d" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="%d" cy="%d" r="4.5"/>'%(n,x,y)
arrow='<path id="exit-arrow.z1pg" class="rm-f-label" data-layer="decorations" d="M551,1264 L578,1264 L572,1257 L593,1265 L572,1273 L578,1266 L551,1266 Z"/>'
subprocess.run(['git','checkout','286dda0','--','out/decor.svg'])  # start from the empty groups
t=open('out/decor.svg').read()
for g,els in {'far-land':[water],'zazalda-west':big+[hut(5,1032,891)],'vozold':small+[arrow,dec_arrow('exit-arrow.z1pi',(507,938),(519,974),17,12,5),hut(6,480,1118),hut(7,446,782)],'zazalda-east':[hut(1,1534,766),hut(2,1375,928),hut(3,1475,1029)],'zazalda-south':[hut(4,1089,1153)],'ramparts':turrets}.items():
    t=re.sub(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(els)+'\n',t)
open('out/decor.svg','w').write(t)
