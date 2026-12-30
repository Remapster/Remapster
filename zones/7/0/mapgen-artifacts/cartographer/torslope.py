# slope picture of a part of the Tor (fine smoothing), floor pieces' edges, heights every other px
import sys,re;sys.path[:0]=['.','scratch']
import numpy as np,measure
from scipy import ndimage as nd
from PIL import Image,ImageDraw
def field(f,k,sig):
    fin=np.isfinite(f);c=nd.gaussian_filter(fin.astype(float),sig);g=np.where(fin,nd.gaussian_filter(np.where(fin,f,0),sig)/np.maximum(c,1e-6),np.nan)
    gy,gx=np.gradient(g,1.25/k);return g,gy,gx,np.degrees(np.arctan(np.hypot(gx,gy)))
if __name__=='__main__':
    x0,y0,x1,y1=map(int,sys.argv[1:5]);Z=int(sys.argv[5]);out=sys.argv[6];svg=sys.argv[7] if len(sys.argv)>7 else 'out/drawing.svg'
    f,k,o=measure.heights('land',x0-3,y0-3,x1+3,y1+3);g,gy,gx,s=field(f,k,.7)
    p=int(3*k);g=g[p:-p,p:-p];s=s[p:-p,p:-p];o=(x0,y0)
    v=np.nan_to_num(s,nan=90);im=np.zeros(v.shape+(3,));t=np.clip(v/90,0,1)[...,None]
    im=(1-t)*np.array([255,255,255])+t*np.array([120,0,0]);im[(v>=50)&(v<62)]=(255,170,60);im[(v>=62)&(v<70)]=(225,90,40);im[~np.isfinite(g)]=(0,0,0)
    im[v<50]=im[v<50]*np.array([.8,1,.8])
    im=Image.fromarray(im.clip(0,255).astype('uint8')).resize((v.shape[1]*Z//int(k),v.shape[0]*Z//int(k)),0);d=ImageDraw.Draw(im)
    q=lambda a,b:((a-x0)*Z,(b-y0)*Z)
    for m in re.finditer(r'<path [^>]*/>',open(svg).read()):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]))
        for r in a['d'].split('M')[1:]:
            pt=[tuple(map(float,t.split(','))) for t in re.findall(r'-?[\d.]+,-?[\d.]+',r)]
            if a['d'].strip().endswith('Z'):pt.append(pt[0])
            if any(x0-9<u<x1+9 and y0-9<t<y1+9 for u,t in pt): d.line([q(*t) for t in pt],fill='blue' if a['data-layer'].startswith('floor') else 'black',width=2)
    st=2 if Z>=16 else 4
    for y in range(y0+1,y1,st):
        for x in range(x0+1,x1,st):
            h=g[int((y-y0+.5)*k),int((x-x0+.5)*k)]
            if np.isfinite(h): d.text(q(x+.2,y+.2),f'{h:.0f}',fill='black')
    for a in range(x0,x1,4): d.text(q(a,y0),str(a),fill='red',stroke_width=2,stroke_fill='white');d.line([q(a,y0),q(a,y0+.5)],fill='red')
    for a in range(y0,y1,4): d.text(q(x0,a),str(a),fill='red',stroke_width=2,stroke_fill='white');d.line([q(x0,a),q(x0+.5,a)],fill='red')
    im.save(out);print(im.size)
