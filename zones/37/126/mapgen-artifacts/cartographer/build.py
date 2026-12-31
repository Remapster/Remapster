import re,json,math
src=open('drawing.svg').read();src=src[:src.index('</defs>')+7]+'\n</svg>\n'
G={};order=[]
def grp(i,n):
    G[i]=(n,[]);order.append(i)
for a,b in [('north-hall','North hall'),('northwest-hall','Northwest hall'),('northeast-hall','Northeast hall'),
 ('west-hall','West hall'),('east-hall','East hall'),('central-hall','Central hall'),
 ('southwest-crossing','Southwest crossing'),('southeast-crossing','Southeast crossing'),
 ('south-hall-west','South hall, west'),('south-hall-east','South hall, east'),
 ('west-chamber','Six-sided chamber, west'),('east-chamber','Six-sided chamber, east')]: grp(a,b)
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
m=lambda pts:[(2048-x,y) for x,y in pts]
def d(pts,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
def floor(g,pts,l=0): G[g][1].append(f'<path id="floor-{g}-L{l}" class="rm-f-floor_built" data-layer="floor-L{l}" d="{d(pts,True)}"/>')
def wall(g,i,pts,z=False,x=''): G[g][1].append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{x} d="{d(pts,z)}"/>')
def both(gw,ge,iw,ie,s):
    p=P(s) if isinstance(s,str) else s
    wall(gw,iw,p); wall(ge,ie,m(p))
# north hall
L=P('768,702 822,702 832,692 832,664 845,651 886,651 896,641 896,536 883,523 883,485 909,459 947,459 960,472')
B=P('768,754 822,754 832,764 832,792 845,805 947,805 973,779 973,740 985,728')
floor('north-hall',L+m(L)[::-1]+m(B)+B[::-1])
wall('north-hall','wall-t3ed2b',P('768,718')+L+m(L)[::-1]+P('1280,718'))
wall('north-hall','wall-t41678',P('768,738')+B+m(B)[::-1]+P('1280,738'))
both('north-hall','north-hall','ledge-north-ramp-west','ledge-north-ramp-east','871,651 871,745')
both('north-hall','north-hall','ledge-north-landing-west','ledge-north-landing-east','909,714 909,805')
wall('north-hall','ledge-tfaf6b',P('960,512 973,523 1075,523 1088,512'))
wall('north-hall','ledge-t72480',P('960,688 973,677 1075,677 1088,688'))
both('north-hall','north-hall','ledge-t4b296','ledge-tb3803','936,538 947,549 947,651 936,662')
# corner halls
O=P('768,702 740,702 730,692 730,626 717,613 563,613 525,651 525,805 538,818 604,818 614,828 614,854')
I=P('768,754 676,754 666,764 666,854')
f=O+I[::-1]
floor('northwest-hall',f);floor('northeast-hall',m(f))
c=('northwest-hall','northeast-hall')
both(*c,'wall-t689ba','wall-t58062',P('768,718')+O+P('630,854'))
both(*c,'wall-t73062','wall-t64d91',P('768,738')+I+P('650,854'))
both(*c,'ledge-t07779','ledge-tb8623','688,702 640,702 614,728 614,776')
both(*c,'ledge-corner-north-west','ledge-corner-north-east','730,664 686,664')
both(*c,'ledge-corner-south-west','ledge-corner-south-east','576,818 576,773')
# bell halls; T maps the west one onto the others
def bell(g,T,ids,door):
    # NB T: list->list
    lt=P('630,868 611,868 611,933 621,946 645,946 653,956 653,964 647,974 621,974')
    v=lambda p:[(x,1968-y) for x,y in p]
    rt=P('650,868 704,868 730,894 730,948 740,958 770,958')
    ch=P('621,974 621,946 531,946 531,960 519,960 519,1008 531,1008 531,1022 621,1022 621,994')
    fl=P('630,854')+lt+ch[1:-1]+v(lt)[::-1]+P('630,1114 650,1114')+v(rt)+rt[::-1]+P('650,854')
    fl=[q for k,q in enumerate(fl) if k==0 or q!=fl[k-1]]
    floor(g,T(fl))
    wall(g,ids[0],T(P('630,854')+lt)); wall(g,ids[1],T(P('630,1114')+v(lt)))
    wall(g,ids[2],T(ch))
    e=[(770,974)]
    wall(g,ids[3],T(P('650,854')+rt)); wall(g,ids[4],T(P('650,1114')+v(rt)))
    if door: # jambs where no hall wall stands
        wall(g,g+'-j1',T(P('770,958 770,974')));wall(g,g+'-j2',T(P('770,994 770,1010')))
S=lambda p:[(1536-x,y+256) for x,y in p]
bell('west-hall',lambda p:p,['wall-t3c117','wall-tf5b87','wall-t8d8be','wall-t02bb1','wall-tebd40'],0)
bell('east-hall',m,['wall-tb40a0','wall-te98fc','wall-t7bb14','wall-teec56','wall-tf287a'],0)
bell('south-hall-west',S,['wall-t31b6d','wall-t0ab70','wall-t84a26','wall-td9221','wall-south-hall-w'],0)
bell('south-hall-east',lambda p:m(S(p)),['wall-t0d2d9','wall-t7ed9e','wall-t340c7','wall-t48452','wall-t8b6c1'],0)
# central hall
N=P('770,907 794,907 806,894 880,894 880,861 912,861 912,894')
Q=P('770,1061 794,1061 806,1074 880,1074 880,1110')
R=P('912,1110 912,1074')
floor('central-hall',N+m(N)[::-1]+m(Q)+m(R)+R[::-1]+Q[::-1])
wall('central-hall','wall-t154ec',P('770,974')+N+m(N)[::-1]+P('1278,974'))
both('central-hall','central-hall','wall-central-sw','wall-central-se',P('770,994')+Q+P('886,1110'))
wall('central-hall','wall-t2c779',P('906,1110')+R+m(R)[::-1]+P('1142,1110'))
# crossings with the high south rooms
A=P('614,1114 614,1204 604,1214 516,1214 516,1266 528,1266 538,1276 538,1317 563,1342 614,1342 614,1366')
C=P('666,1114 666,1204 676,1214 766,1214')
D=P('766,1266 752,1266 742,1276 742,1317 717,1342 666,1342 666,1366')
H=P('630,1366 630,1384 602,1384 602,1477 616,1477 616,1489 664,1489 664,1477 678,1477 678,1384 650,1384 650,1366')
f=A+H+D[::-1]+C[::-1]
floor('southwest-crossing',f);floor('southeast-crossing',m(f))
c=('southwest-crossing','southeast-crossing')
both(*c,'wall-tb6752','wall-t4ca16',P('630,1114')+A+P('630,1366'))
both(*c,'wall-tfb83c','wall-t5c870',P('650,1114')+C+P('766,1230'))
both(*c,'wall-tdf8ac','wall-t1a54d',P('766,1250')+D+P('650,1366'))
both(*c,'wall-t39b69','wall-t6ea6c',H)
both(*c,'ledge-t3a93e','ledge-t00b74','614,1342 614,1268')
both(*c,'ledge-ramp-inner-west','ledge-ramp-inner-east','666,1342 666,1268')
# six-sided chambers: ring round (896,1521), radius 24
r=25;cx,cy=896,1521
a0=math.degrees(math.atan2(21,13)) # rail meets the ring
n=20;st=90+(90-a0);sw=360-2*(90-a0)
ring=[(883,1500)]
for k in range(1,n):
    t=math.radians(st+sw*k/n); ring.append((round(cx+r*math.cos(t)),round(cy-r*math.sin(t))))
ring.append((909,1500))
M=lambda p:[(1792-x,y) for x,y in p]
sh=P('866,1460 853,1460 837,1488')
br=P('883,1472 871,1483 865,1484 859,1498 849,1515 864,1541 878,1566 896,1566')
fw=P('837,1488 859,1498 849,1515 864,1541 844,1553 822,1515')
fs=P('844,1553 864,1541 878,1566 896,1566 896,1589 864,1589')
for g,dx,i,n0 in (('west-chamber',0,('wall-t499ce','wall-west-corridor-e'),40),('east-chamber',256,('wall-t29d01','wall-east-corridor-e'),50)):
    s=lambda p:[(x+dx,y) for x,y in p]
    half=P('866,1370')+sh+br[:4][::-1]
    floor(g,s(half+M(half)[::-1]))
    floor(g,s(P('883,1460')+ring+P('909,1460')),1)
    for k,p in enumerate((fw,fs,M(fs),M(fw))):
        G[g][1].append(f'<path id="floor-{n0+k}" class="rm-f-floor_built" data-layer="floor-L0" d="{d(s(p),True)}"/>')
    wall(g,i[0],s(P('886,1370 866,1370')+sh))
    wall(g,i[1],s(M(P('886,1370 866,1370')+sh)))
    wall(g,f'wall-{g}-pit',s(br+M(br)[::-1][1:]+ring[::-1]),True,' data-pit="1"')
    wall(g,f'wall-{g}-rail-w',s(P('883,1430 883,1472')))
    wall(g,f'wall-{g}-rail-e',s(P('909,1430 909,1472')))
    u=' data-unreached="1"'
    wall(g,f'wall-{n0}',s(P('837,1488 822,1515 844,1553 864,1589 896,1589 928,1589 948,1553 970,1515 955,1488')),False,u)
    wall(g,f'wall-{n0+1}',s(P('837,1488 859,1498')))
    wall(g,f'wall-{n0+2}',s(M(P('837,1488 859,1498'))))
    wall(g,f'wall-{n0+3}',s(P('844,1553 864,1541')),False,u)
    wall(g,f'wall-{n0+4}',s(M(P('844,1553 864,1541'))),False,u)
    wall(g,f'wall-{n0+5}',s(P('896,1589 896,1566')),False,u)
body=''.join(f'<g id="{k}" data-name="{G[k][0]}">\n'+'\n'.join(G[k][1])+'\n</g>\n' for k in order)
out=src.replace('</svg>',body+'</svg>')
cnt={}
def ren(mm):
    i=mm.group(1)
    if re.match(r'((wall|ledge)-t[0-9a-f]{5}|(wall|floor)-[45][0-9])$',i): return mm.group(0)
    k='floor' if i.startswith('floor') else 'ledge' if i.startswith('ledge') else 'wall'
    cnt[k]=cnt.get(k,0)+1
    return f'<path id="{k}-{cnt[k]}"'
out=re.sub(r'<path id="([^"]+)"',ren,out)
open('out/drawing.svg','w').write(out)
