import sys,json,re,numpy as np
sys.path.insert(0,'.')
from PIL import Image,ImageDraw
from scipy import ndimage as ni
from shapely.geometry import shape
import measure
def load(trim):
    im=np.asarray(Image.open(f'heightmap.{trim}.webp').convert('RGBA')).astype(float)
    j=json.load(open(f'heightmap.{trim}.json'))['height']
    h=j['min']+(im[...,0])/255*(j['max']-j['min'])
    h[im[...,3]<128]=np.nan
    return h
def walk(levels=(0,),pieces=None):
    m=Image.new('L',(4096,4096));d=ImageDraw.Draw(m)
    for f in json.load(open('walkable.geojson'))['features']:
        p=f['properties']
        if p['level'] not in levels or (pieces and p['piece'] not in pieces):continue
        g=shape(f['geometry'])
        for q in getattr(g,'geoms',[g]):
            t=Image.new('L',(4096,4096));e=ImageDraw.Draw(t)
            e.polygon([(x*2,y*2) for x,y in q.exterior.coords],fill=1)
            for i in q.interiors:e.polygon([(x*2,y*2) for x,y in i.coords],fill=0)
            m=Image.fromarray(np.asarray(m)|np.asarray(t))
    return np.asarray(m)>0
