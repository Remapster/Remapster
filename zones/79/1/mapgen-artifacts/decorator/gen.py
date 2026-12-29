import re,math
src=open('drawing.svg').read()
def P(id): return re.search(r'<path id="%s"[^>]* d="([^"]*)"'%id,src)[1]
def pts(d): return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)]
def D(p,z=True): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
out={k:[] for k in ['north-west-hollow','main','marsh','west','coast']}
def add(a,s): out[a].append(s)
# --- sea: the whole square less every land
close={48:lambda p:p+[(2048,834),(2048,462)],53:lambda p:p+[(0,470),(0,612)],54:lambda p:p+[(0,458),(0,358)],
 55:lambda p:p+[(0,858),(0,704)],56:lambda p:p+[(0,228),(0,182)],58:lambda p:p+[(496,0),(352,0)]}
sea=['M0,0 L2048,0 L2048,2048 L0,2048 Z']
for n in range(47,76):
    p=pts(P('wall-%d'%n)); sea.append(D(close[n](p) if n in close else p))
def blob(x,y,r,k): 
    f=[1,.85,1.05,.9,1.1,.88,1]; return [(round(x+r*f[(i+k)%7]*math.cos(i*6.2832/7+k)),round(y+r*f[(i+k)%7]*math.sin(i*6.2832/7+k))) for i in range(7)]
isl=[blob(*q,k) for k,q in enumerate([(437,256,12),(510,255,7),(527,279,8),(555,294,12),(592,270,8),(515,138,9),(387,502,11),(436,502,11),(459,526,10),(424,600,8),(507,605,12),(540,627,10),(223,703,8),(434,898,8),(836,230,7)])]
isl+=[pts(s) for s in ['456,282 470,268 482,276 498,276 500,288 478,294 460,292','258,104 274,92 290,104 276,116','834,188 846,188 852,204 844,212 836,204',
'484,540 494,532 502,546 492,562 483,554','416,560 430,550 448,550 452,564 436,570','230,550 240,546 251,562 240,571','268,544 282,538 297,562 284,564','194,630 206,628 224,648 210,655',
'94,661 104,648 124,643 118,660 104,671','305,665 326,659 331,670 316,681','209,780 222,771 232,776 248,767 254,784 236,802 222,792','489,1076 500,1067 514,1068 512,1080 496,1085',
'594,562 602,549 613,558 612,573 602,572','770,536 776,518 787,538 782,547','834,562 842,546 856,545 863,558 846,575','801,632 812,623 826,640 806,643','717,700 730,687 741,702 730,713',
'851,716 860,705 884,701 887,712 864,725','560,704 566,692 580,691 589,706 578,719 564,715','526,92 540,82 547,98 534,109']]
sea+=[D(p) for p in isl]
add('coast','<path id="water.sea" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="%s"/>'%' '.join(sea))
for i,p in enumerate(isl): add('coast','<path id="islet-%d" class="rm-s-decoration" data-layer="decorations" data-unreached="1" d="%s"/>'%(i+1,D(p)))
def R(p,z=True):
    n=len(p); o='M%d,%d'%p[0]; q=lambda i:p[i%n] if z else p[max(0,min(n-1,i))]
    for i in range(n if z else n-1):
        a,b,c,d=q(i-1),q(i),q(i+1),q(i+2)
        o+=' C%d,%d %d,%d %d,%d'%(round(b[0]+(c[0]-a[0])/7),round(b[1]+(c[1]-a[1])/7),round(c[0]-(d[0]-b[0])/7),round(c[1]-(d[1]-b[1])/7),*c)
    return o+(' Z' if z else '')
# --- marsh and ponds: the holes the floor leaves
def holes(f): return [pts(s+'Z') for s in P(f).split('Z')[1:] if s.strip()]
h2=holes('floor-2'); 
def pond(area,name,p,edge):
    add(area,'<path id="water.%s" class="rm-f-pond" data-layer="water" d="%s"/>'%(name,R(p)))
    add(area,'<path id="edge.%s" class="rm-s-water_edge" data-layer="decorations" d="%s"/>'%(name,R(edge or p,not edge)))
def rot(p,start,n): # n points from start, going round
    i=p.index(start); return [p[(i+k)%len(p)] for k in range(n)]
a=h2[0]; pond('main','pond-south-top',a,rot(a,(1236,1029),7)+[(1224,1033)] if 0 else [q for q in rot(a,(1236,1029),len(a))])
pond('main','pond-south-low',h2[1],None)
c=h2[2]; pond('main','pond-east-top',c,rot(c,(1369,969),5))
pond('main','pond-east-mid',h2[3],None)
e=h2[4]; pond('main','pond-east-low',e,rot(e,(1353,1044),len(e)-1))
pond('marsh','marsh',h2[5],None)
n=holes('floor-1')[0]; pond('north-west-hollow','pond-north',n,None)
w=holes('floor-3')[0]; pond('west','pond-west',w,rot(w,(710,1362),len(w)-1))
# --- stencils
SZ={'mountain':(120,80,60,78),'hill':(36,34,18,32),'tree':(44,52,22,50),'hut':(32,28,16,26)}
def st(area,k,x,y,s=1,flip=0,layer='decorations',id=None):
    W,H,ax,ay=SZ[k]
    t=' transform="translate(%d 0) scale(-1 1)"'%(2*x) if flip else ''
    g=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
    add(area,'<use%s href="#rm-%s" data-layer="%s" x="%s" y="%s" width="%s" height="%s"%s/>'%(' id="%s"'%id if id else '',k,layer,g(x-ax*s),g(y-ay*s),g(W*s),g(H*s),t))
def hills(area,*l):
    for i,(x,y) in enumerate(l): st(area,'hill',x,y,[1,1.08,.94][(x+i)%3],(x//2+i)%2)
def mtn(area,x,y,s=1,f=0): st(area,'mountain',x,y,s,f)
exec(open('scratch/hills.py').read())
st('marsh','tree',1102,1272,1,0,'landmarks','marsh-tree')
st('main','hut',1406,1165,1,0,'landmarks','camp-tent')
base=re.sub(r'(<g id="[^"]*"[^>]*>\n).*?(</g>)',r'\1\2',open('scratch/r0-decor.svg').read(),flags=re.S)
for k,v in out.items():
    base,n=re.subn(r'(<g id="%s"[^>]*>\n)'%k,lambda m:m[1]+'\n'.join(v)+'\n',base); assert n==1
open('out/decor.svg','w').write(base)
