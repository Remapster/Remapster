import re,sys,json,numpy as np,shapely
sys.path.insert(0,'.')
import measure
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
SVG='out/drawing.svg'
def els(f=SVG):
    out=[]
    for m in re.finditer(r'<path ([^>]*)/>',open(f).read()):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m.group(1)))
        subs=[]
        for s in re.split(r'(?=M)',a['d']):
            p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[, ](-?[\d.]+)',s)]
            if p: subs.append((p,'Z' in s))
        a['subs']=subs; out.append(a)
    return out
def poly(a):
    g=shapely.Polygon()
    for p,_ in a['subs']:
        if len(p)>2: g=g.symmetric_difference(shapely.Polygon(p).buffer(0))
    return g
def rast(g,box,k=4):
    w,h=int((box[2]-box[0])*k),int((box[3]-box[1])*k)
    x,y=np.meshgrid(box[0]+(np.arange(w)+.5)/k,box[1]+(np.arange(h)+.5)/k)
    shapely.prepare(g)
    return shapely.contains_xy(g,x,y)
def H(l,box): return measure.floor_heights(l,*box)[0]
def comps(m,box,mn=10,k=4):
    lab,n=ndi.label(m,np.ones((3,3)));r=[]
    for i,s in enumerate(ndi.find_objects(lab)):
        c=(lab[s]==i+1).sum()
        if c>=mn:r.append((c/k/k,box[0]+s[1].start/k,box[1]+s[0].start/k,box[0]+s[1].stop/k,box[1]+s[0].stop/k,s,i+1))
    return sorted(r,key=lambda q:-q[0]),lab
