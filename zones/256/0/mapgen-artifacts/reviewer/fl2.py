from PIL import Image,ImageChops,ImageFilter
import collections
W=Image.open('scratch/w.png');F=Image.open('scratch/f.png')
def comps(A,name):
    # erode by 2
    A=A.filter(ImageFilter.MinFilter(7)); p=A.load(); seen=set(); out=[]
    for y in range(2048):
        for x in range(2048):
            if p[x,y] and (x,y) not in seen:
                q=[(x,y)];seen.add((x,y));c=[]
                while q:
                    a=q.pop();c.append(a)
                    for d in((1,0),(-1,0),(0,1),(0,-1)):
                        b=(a[0]+d[0],a[1]+d[1])
                        if 0<=b[0]<2048 and 0<=b[1]<2048 and p[b] and b not in seen: seen.add(b);q.append(b)
                xs=[a[0] for a in c];ys=[a[1] for a in c]
                out.append((len(c),min(xs),min(ys),max(xs),max(ys)))
    out.sort(reverse=True); print(name); [print(o) for o in out if o[0]>15][:0]
    for o in out[:30]: print(o)
n=lambda I:I.point(lambda v:255 if v else 0)
W,F=n(W),n(F)
comps(ImageChops.subtract(W,F),'walked, not floor'); comps(ImageChops.subtract(F,W),'floor, not walked')
