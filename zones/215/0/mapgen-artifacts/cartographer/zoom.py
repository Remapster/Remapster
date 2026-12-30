from t3 import *
import colorsys
def z(b,Z=48,lo=None,hi=None,src=SVG):
    u0,v0,u1,v1=[int(round((b[i]-B[i%2])*4)) for i in range(4)]
    H0=h[v0:v1,u0:u1];lo=np.nanmin(H0) if lo is None else lo;hi=np.nanmax(H0) if hi is None else hi
    k=Z//4;im=np.full(H0.shape+(3,),50,np.uint8)
    for y,x in zip(*np.nonzero(np.isfinite(H0))):
        t=min(1,max(0,(H0[y,x]-lo)/(hi-lo)));im[y,x]=[int(255*c) for c in colorsys.hsv_to_rgb(.72*(1-t),.5,1 if flat[v0+y,u0+x] else .6)]
    I=Image.fromarray(im).resize((im.shape[1]*k,im.shape[0]*k),0);d=ImageDraw.Draw(I)
    for y in range(0,H0.shape[0],2):
        for x in range(0,H0.shape[1],2):
            if np.isfinite(H0[y,x]): d.text((x*k,y*k),'%.0f'%H0[y,x],fill=(0,0,0))
    for a in els(src):
        if not a['data-layer'].startswith('floor'):continue
        for p,c in a['subs']:
            q=[((x-b[0])*Z,(y-b[1])*Z) for x,y in p];q.append(q[0])
            d.line(q,fill=(200,0,200) if a['id']!='floor-200' else (255,0,0),width=3)
            vis=[v for v in q if 5<v[0]<I.width-30 and 5<v[1]<I.height-15]
            if vis:d.text(vis[0],a['id'][6:],fill=(255,255,255),stroke_width=3,stroke_fill=(120,0,120))
    for g in range(int(np.ceil(b[0])),int(b[2])+1):
        if g%2==0:d.text(((g-b[0])*Z,0),str(g),fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
    for g in range(int(np.ceil(b[1])),int(b[3])+1):
        if g%2==0:d.text((0,(g-b[1])*Z),str(g),fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
    return I
ZB=dict(A=(1266,1025,1284,1034),B=(1291,1030,1321,1044),C=(1254,1080,1268,1098),D=(1338,1030,1366,1044),G=(1256,1166,1284,1176),K=(1304,1096,1322,1110),M=(1355,1108,1368,1126))
if __name__=='__main__':
    src=sys.argv[2] if len(sys.argv)>2 else SVG
    for n,b in ZB.items(): z(b,48,src=src).save(f'views/{sys.argv[1]}_{n}.png')
