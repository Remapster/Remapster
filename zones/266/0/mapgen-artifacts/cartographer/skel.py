import sys;sys.path.insert(0,'scratch')
from base import *
from PIL import ImageFont
H=np.load('scratch/H.npy');W4=np.load('scratch/W.npy')
def water():
    s=open('walls.svg').read()
    def P(i):
        m=re.search(r'id="wall-'+i+r'"[^>]*? d="([^"]+)"',s).group(1)
        return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m)]
    west=[(791,548),(789,561),(791,580),(791,641)]
    t=P('t5bb80');west+=t[t.index((785,648)):]
    t=P('t69e63');west+=t[:t.index((861,1101))+1]
    west+=[(868,1107),(877,1108),(887,1102),(933,1103),(952,1101),(963,1102),(970,1106),(976,1124),(971,1140),(971,1161)]
    west+=P('t24b88')+P('t1dbef')+P('ta8e70')+[(1006,1460),(1002,1484)]+P('te0361')[::-1]
    east=P('t0d8b0'); i=east.index((1367,546)); 
    e=[(809,548),(811,575),(811,589),(809,619),(809,641),(815,648),(816,657)]
    t=P('t329c8');e+=t[:t.index((810,667))+1][::-1]
    t=P("tb4dc4");e+=t[t.index((864,1082)):][::-1]
    t=east; e+=t[:i+1]
    j=t.index((1385,547)); f=t[j:]+P('tec34e')[::-1][1:]
    d=P('td2289');f+=d[::-1][2:]+[(1014,1140)]+P('t17ead')[::-1]+P('t73232')+P('t0f3e1')+[(1042,1460),(1046,1484)]+P('t69158')
    # t17ead runs south to north
    return west,e,f
if __name__=='__main__':
    west,e,f=water()
    json.dump([west,e,f],open('scratch/water.json','w'))
    # closed river polygon
    poly=west+f[::-1]+e[::-1]
    wm=Image.new('L',(2048,2048));ImageDraw.Draw(wm).polygon(poly,fill=1);wm=np.asarray(wm)>0
    h=np.where(np.isnan(H),-120,H)
    hs=ni.gaussian_filter(h,2.0)
    gy,gx=np.gradient(hs);g=np.hypot(gx,gy)*3.2
    B=(g>1.15)
    B=B.reshape(2048,2,2048,2).mean((1,3))>.5
    B=ni.binary_closing(B,iterations=2)
    n=ni.binary_opening(np.ones(1),iterations=1)
    l,k=ni.label(B,np.ones((3,3)));a=np.bincount(l.ravel())
    ob=ni.find_objects(l);keep=np.zeros(k+1,bool)
    for i,o in enumerate(ob,1):
        d=max(o[0].stop-o[0].start,o[1].stop-o[1].start)
        keep[i]=d>34
    B=keep[l]
    F=~B;l,k=ni.label(F);a=np.bincount(l.ravel());B|=(a<140)[l]&F
    wl=wm&~ni.binary_erosion(wm)
    np.savez('scratch/s1.npz',B=B,wm=wm,wl=wl)
    # faces of (not barrier, not water line)
    im=np.full((2048,2048,3),235,np.uint8);W=W4[::2,::2]
    im[W]=(150,215,150);im[wm]=(150,190,230);im[B]=(110,50,30)
    Fr=~B&~wl;l,k=ni.label(Fr);a=np.bincount(l.ravel());
    I=Image.fromarray(im);d=ImageDraw.Draw(I);np.save('scratch/faces.npy',l)
    for i in range(1,k+1):
        if a[i]<250:continue
        dt=ni.distance_transform_edt(l==i);y,x=np.unravel_index(dt.argmax(),dt.shape)
        d.text((x-6,y-5),str(i),fill=(200,0,0),font=ImageFont.load_default(13));print(i,a[i],x,y,round(float(H[y*2,x*2]),1),end=' | ')
    I.crop((200,280,1850,1800)).save('scratch/faces.png')
