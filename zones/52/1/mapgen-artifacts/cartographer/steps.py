import re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
z=np.load('scratch/h.npz');G,s=z['G'],z['s'];X0,Y0=640,610
t=open('out/drawing.svg').read()
fl=Image.new('1',(1440,1500));d=ImageDraw.Draw(fl);wl=Image.new('1',(1440,1500));w=ImageDraw.Draw(wl)
for tag in re.findall(r'<path [^>]*>',t):
    D=re.search(r' d="([^"]*)"',tag)[1]
    subs=[[((int(a)-X0)*2,(int(b)-Y0)*2) for a,b in re.findall(r'(-?\d+),(-?\d+)',q)] for q in D.split('M')[1:]]
    if 'floor-L' in tag and 'rm-f-floor' in tag:
        d.polygon(subs[0],fill=1)
        for h in subs[1:]: d.polygon(h,fill=0)
    if 'data-layer="walls"' in tag:
        for q in subs: w.line(q,fill=1,width=2)
far=nd.distance_transform_edt(~np.asarray(wl))/2
m=(s>30)&np.asarray(fl)&(far>3.5)
lab,n=nd.label(nd.binary_dilation(m,iterations=2))
for i,b in enumerate(nd.find_objects(lab),1):
    k=(lab==i)&m
    if k.sum()<20: continue
    g=G[lab==i]
    print('box',X0+b[1].start/2,Y0+b[0].start/2,X0+b[1].stop/2,Y0+b[0].stop/2,'cells',k.sum(),'h %.1f-%.1f'%(g.min(),g.max()),'slope max %.0f'%s[k].max())
