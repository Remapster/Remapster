import re
W=[(666,1052),(666,606),(717,554),(717,458),(878,458),(941,458),(941,481),(950,494),(966,494),(986,468)]
W=[p for p in W if p!=(878,458)]
D=[(666,1028),(541,1028),(528,1008),(528,920),(541,900),(666,900)]
m=lambda P:[(2048-x,y) for x,y in P]
west=[(666,1052)]+D+W[1:]
rim=west+m(west)[::-1]
col=[(878,458),(878,468),(881,479),(886,484),(906,484),(911,479),(914,468),(914,458)]
post=[(666,1204),(710,1204),(717,1207),(717,1233),(710,1236),(666,1236)]
curve=[(666,1052),(717,1070),(734,1140),(819,1236),(921,1296),(970,1345)]
curve=curve+[(1024,1364)]+m(curve)[::-1]
def pil(cy): return [(912,cy+13),(907,cy+18),(896,cy+20),(885,cy+18),(880,cy+13),(880,cy-8),(885,cy-13),(896,cy-15),(907,cy-13),(912,cy-8)]
d=lambda P,z=0:"M"+" L".join("%d,%d"%p for p in P)+(" Z" if z else "")
# floor: rim, stepping round the half columns and the posts
def ins(P,a,seg,rev=0):
    i=P.index(a); return P[:i+1]+(seg[::-1] if rev else seg)+P[i+1:]
w2=ins(west,(717,458),col)
fl=w2+m(w2)[::-1]
fl=fl+[(1382,1204)]+m(post)[1:]+[(1382,1476),(666,1476)]+post[::-1]
P={'wall-t93bc1':pil(808),'wall-t10b44':pil(1115),'wall-t47a22':pil(1320)}
E={'wall-t9e5de':m(pil(808)),'wall-t869c6':m(pil(1115)),'wall-t42516':m(pil(1320))}
P.update(E)
out=['<g id="arena" data-name="Arena">',
 '<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="%s"/>'%(d(fl,1)+" "+" ".join(d(p,1) for p in P.values()))]
def wl(i,pts,z=0,un=0): out.append('<path id="%s" class="rm-s-wall_built" data-layer="walls"%s d="%s"/>'%(i,' data-unreached="1"' if un else '',d(pts,z)))
wl('wall-t6074e',rim); wl('wall-tdb893',col); wl('wall-t2ad68',m(col))
wl('wall-1',curve)
wl('wall-2',[(666,1052),(666,1476),(1382,1476),(1382,1052)],un=1)
wl('wall-t91e56',post,un=1); wl('wall-t9ee51',m(post),un=1)
for k,p in P.items(): wl(k,p,1,k in('wall-t47a22','wall-t42516'))
out.append('</g>')
s=open('out/drawing.svg').read()
s=re.sub(r'<g id="arena".*</g>\n','',s,flags=re.S).replace('</svg>',"\n".join(out)+'\n</svg>')
open('out/drawing.svg','w').write(s)
