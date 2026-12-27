import re
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def d(p,z=False): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
# west pond: shores from the floor's edge, sides on the walls
wn=P("627,1272 642,1263 652,1273 665,1274 680,1261 709,1263 716,1256 724,1256 730,1249 741,1249 749,1255 762,1258")
we=P("764,1270 778,1279 771,1300 774,1318 772,1335 782,1350 776,1364 772,1382 772,1391 779,1408 764,1419")
ws=P("766,1434 749,1433 740,1439 730,1439 716,1432 709,1425 680,1427 665,1414 652,1415 645,1423 636,1425 627,1414")
ww=P("626,1406 610,1401 598,1407 588,1402 580,1405 554,1404 541,1398 524,1381 508,1364 508,1322 525,1306 541,1289 554,1284 580,1283 589,1287 600,1281 618,1288 626,1282")
isl=P("613,1339 614,1352 624,1363 642,1370 667,1372 689,1390 717,1390 729,1377 736,1357 735,1324 727,1308 714,1297 686,1299 667,1316 642,1318 624,1325")
# stream and pool
s1=P("1033,659 1017,684 1010,690 1000,691 990,684 983,673 962,664 946,671 938,667")
hill=P("935,631 941,620 931,610 906,600 877,602 866,600 858,613 862,628 859,666 871,675 882,674")
s2=P("903,680 908,689 907,712 901,725 902,748 907,762 907,779")
shelf=P("892,786 888,797")
s3=P("894,805 881,818 870,813 859,802 856,788 859,779 872,773 885,747 886,698 880,691 864,690 850,683 839,673 852,645 851,627 844,611 847,595 853,589 869,590 883,584 895,584 911,591 935,590 941,602 955,615 968,614 975,599 984,590 1004,583 1017,589 1029,602 1030,606")
mouth=P("1036,621 1036,647 1035,652")
import math
T=0.8
def segs(p,closed=False):
    """rounded curve through all points: tangents along the neighbours, handles a third of the shorter side"""
    n=len(p); out=[]
    def tan(i):
        if closed: q,r=p[i-1],p[(i+1)%n]
        elif i in(0,n-1): return None
        else: q,r=p[i-1],p[i+1]
        # bisecting tangent: unit directions summed
        a=(p[i][0]-q[0],p[i][1]-q[1]); b=(r[0]-p[i][0],r[1]-p[i][1])
        la,lb=math.hypot(*a),math.hypot(*b)
        v=(a[0]/la+b[0]/lb,a[1]/la+b[1]/lb); l=math.hypot(*v) or 1
        return v[0]/l,v[1]/l
    for i in range(n if closed else n-1):
        j=(i+1)%n; L=math.dist(p[i],p[j]); h=min(L/3,9)*T
        t,u=tan(i),tan(j)
        while True:  # no farther than 1 px from the floor's straight edge, so that the line covers it
            c1=(p[i][0]+t[0]*h,p[i][1]+t[1]*h) if t else p[i]
            c2=(p[j][0]-u[0]*h,p[j][1]-u[1]*h) if u else p[j]
            e=[abs((p[j][0]-p[i][0])*(c[1]-p[i][1])-(p[j][1]-p[i][1])*(c[0]-p[i][0]))/L for c in(c1,c2)]
            if .75*max(e)<=1 or h<1: break
            h*=.95
        out.append((p[i],c1,c2,p[j]))
    return out
def cd(p,closed=False):
    return ' '.join('C%.1f,%.1f %.1f,%.1f %d,%d'%(*a,*b,*e) for _,a,b,e in segs(p,closed))
def curve(p,closed=False): return 'M%d,%d '%p[0]+cd(p,closed)+(' Z' if closed else '')
def dev():
    m=[]
    for k,p,z in [('s1',s1,0),('s2',s2,0),('s3',s3,0),('wn',wn,0),('ws',ws,0),('isl',isl,1)]:
        w=0
        for a,b,c,e in segs(p,z):
            L=math.dist(a,e)
            for i in range(21):
                t=i/20; q=[(1-t)**3*a[x]+3*(1-t)**2*t*b[x]+3*(1-t)*t*t*c[x]+t**3*e[x] for x in(0,1)]
                w=max(w,abs((e[0]-a[0])*(q[1]-a[1])-(e[1]-a[1])*(q[0]-a[0]))/L)
        m.append((k,round(w,2)))
    return m
print(dev())
def line(p): return ' '.join('L%d,%d'%q for q in p)
stream='M%d,%d '%s1[0]+cd(s1)+' '+line(hill+[s2[0]])+' '+cd(s2)+' '+line(shelf+[s3[0]])+' '+cd(s3)+' '+line(mouth)+' Z'
pond='M%d,%d '%wn[0]+cd(wn)+' '+line(we+[ws[0]])+' '+cd(ws)+' '+line(ww)+' Z'
def w(i,c,p,l=None): l=l or ('decorations' if 'edge' in c else 'water'); return f'<path id="{i}" class="{c}" data-layer="{l}" d="{p}"/>'
E='rm-s-water_edge'
def arrow(i,x,y,a): return f'<use id="{i}" href="#rm-one-way" data-layer="decorations" x="{x-44}" y="{y-21}" width="112" height="40"'+(f' transform="rotate({a} {x} {y})"' if a else '')+'/>'
add={
'north-chamber':[w('water-stream','rm-f-pond',stream),
 w('shore-stream-east',E,curve(s1)),w('shore-stream-south',E,curve(s2)),w('shore-stream-west',E,curve(s3)),w('shore-stream-mouth',E,d(mouth))],
'west-chamber':[w('water-west-pond','rm-f-pond',pond),
 w('shore-pond-north',E,curve(wn)),w('shore-pond-south',E,curve(ws)),w('shore-pond-island',E,curve(isl,1))],
'south-tunnels':[arrow('drop-west-ledge',896,1407,0)],
'south-east-tunnels':[arrow('drop-east-ledge',1155,1285,180)],
}
s=open('decor.svg').read()
s=re.sub(r'<(path|use) id="(water-|shore-|drop-)[^>]*/>\n','',s)
for g,L in add.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m[1]+'\n'.join(L)+'\n',s); assert n==1
open('out/decor.svg','w').write(s)
