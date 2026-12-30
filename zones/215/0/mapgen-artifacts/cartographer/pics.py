from t2 import *
import colorsys
def panel(b,Z=12,old=None,f_=SVG):
    u0,v0,u1,v1=[int((b[i]-B[i%2])*4) for i in range(4)]
    H0=h[v0:v1,u0:u1];s_=S[v0:v1,u0:u1]
    t=np.clip((H0+22)/38,0,1)
    im=np.full(H0.shape+(3,),60,np.uint8)
    for y,x in zip(*np.nonzero(np.isfinite(H0))):
        im[y,x]=[int(255*c) for c in colorsys.hsv_to_rgb(.7*(1-t[y,x]),.6,1 if s_[y,x]<50 else .5)]
    k=Z//4
    I=Image.fromarray(im).resize((im.shape[1]*k,im.shape[0]*k),0);d=ImageDraw.Draw(I)
    for src,col in(([(old,(255,255,255))] if old else [])+[(f_,(0,0,0))]):
        for a in els(src):
            if not a['data-layer'].startswith('floor'):continue
            for p,c in a['subs']:
                q=[((x-b[0])*Z,(y-b[1])*Z) for x,y in p];q.append(q[0])
                if max(x for x,_ in q)<0 or min(x for x,_ in q)>I.width or max(y for _,y in q)<0 or min(y for _,y in q)>I.height:continue
                d.line(q,fill=col,width=2)
                vis=[v for v in q if 5<v[0]<I.width-30 and 5<v[1]<I.height-15]
                if vis and a['id']!='floor-200': d.text(vis[len(vis)//2],a['id'][6:],fill=(255,0,200),stroke_width=2,stroke_fill=(255,255,255))
    for g in range(int(-(-b[0]//5)*5),int(b[2]),5): d.text(((g-b[0])*Z,0),str(g),fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
    for g in range(int(-(-b[1]//5)*5),int(b[3]),5): d.text((0,(g-b[1])*Z),str(g),fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
    return I
BX=dict(nw=(1248,1026,1312,1070),ne=(1312,1026,1380,1070),w1=(1248,1066,1290,1116),w2=(1248,1112,1290,1162),e1=(1345,1066,1385,1116),e2=(1345,1110,1385,1160),sw=(1248,1144,1312,1184),se=(1312,1144,1380,1184))
if __name__=='__main__':
    old=sys.argv[2] if len(sys.argv)>2 else None
    for n,b in BX.items(): panel(b,20,old).save(f'views/{sys.argv[1]}_{n}.png')
