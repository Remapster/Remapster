import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
X0,Y0=640,610
z=np.load('scratch/h.npz');G,s,bad=z['G'],z['s'],z['bad']
B={
'tower-w-top':[(809,1050),(810,1068),(809,1086),(798,1098),(780,1104),(760,1106),(744,1112)],
'tower-w-e':[(822,1060),(825,1100)],
'D-n':[(933,820),(955,822),(972,828),(984,838),(998,842),(1014,838),(1030,836),(1041,843),(1042,884),(1055,887),(1071,889),(1076,912),(1083,930),(1083,942)],
'D-s':[(903,854),(925,851),(950,851),(965,858),(975,872),(988,886),(1000,894),(1002,908)],
'pillar':[(1013,940),(1012,916),(1022,912),(1033,914),(1031,925),(1034,938)],
'B-n':[(1106,1004),(1122,999),(1123,994)],
'B-w':[(1076,1015),(1100,1012),(1118,1010),(1131,1011),(1135,1020),(1133,1040),(1136,1060),(1135,1078)],
'B-e':[(1178,932),(1176,950),(1168,964),(1168,985),(1170,1005),(1167,1024),(1166,1036),(1175,1036)],
'B-se':[(1143,1070),(1143,1062),(1147,1051),(1156,1049),(1168,1049)],
'B-hill':[(1136,962),(1147,967),(1157,966),(1159,935)],
'F-s':[(762,889),(784,885),(794,872)],
'G-w':[(874,935),(874,957),(882,968),(897,982),(905,990)],
'G-e':[(985,950),(984,966),(970,982),(952,986),(952,1002)],
'H-e':[(838,1000),(846,1004),(853,1015),(858,1034)],
'L-w':[(1001,1062),(1003,1100),(1002,1128),(1018,1142),(1040,1146)],
'L-n':[(996,1033),(1010,1031),(1030,1029),(1050,1028),(1068,1027),(1067,1018),(1068,1004),(1076,1003)],
'trench':[(1216,1240),(1216,1310)],
'south':[(1020,1326),(1050,1326)],
}
seeds=[(1040,1290),(1140,1280),(1040,1100),(1060,1215),(930,970),(830,1030),(790,1160),(780,860),(830,800),(865,740),(970,840),(1055,930),(1150,1000),(1260,1110),(1202,1060),(885,815)]
import json as _j
from shapely.geometry import shape as _s
for _f in _j.load(open('walkable.geojson'))['features']:
    if _f['properties'].get('piece')==3 and _f['properties']['kind']=='walkable':
        _g=_s(_f['geometry']); _g=max(_g.geoms,key=lambda q:q.area) if hasattr(_g,'geoms') else _g
        B['plateau']=[tuple(p[:2]) for p in _g.buffer(1).buffer(-1).exterior.coords]
def run(T=31):
    m=(s<T)&~bad
    im=Image.fromarray((m*255).astype(np.uint8));d=ImageDraw.Draw(im)
    for l in B.values(): d.line([((x-X0)*2,(y-Y0)*2) for x,y in l],fill=0,width=3)
    m=np.asarray(im)>0
    lab,n=nd.label(m)
    ids={lab[(y-Y0)*2,(x-X0)*2] for x,y in seeds}-{0}
    w=np.isin(lab,list(ids))
    return w,m,lab
if __name__=='__main__':
    w,m,lab=run()
    for p in seeds: print(p,lab[(p[1]-Y0)*2,(p[0]-X0)*2],end=' ')
    w=nd.binary_closing(w,iterations=3)
    rgb=np.zeros(w.shape+(3,),np.uint8);rgb[...]=np.clip(s*4,0,200)[...,None].astype(np.uint8)
    rgb[w]=rgb[w]//2+np.array([0,110,40],np.uint8)
    im=Image.fromarray(rgb);d=ImageDraw.Draw(im)
    for l in B.values(): d.line([((x-X0)*2,(y-Y0)*2) for x,y in l],fill=(255,80,80),width=1)
    for q in range(700,1360,100):
        d.line([((q-X0)*2,0),((q-X0)*2,1500)],fill=(80,80,200));d.line([(0,(q-Y0)*2),(1440,(q-Y0)*2)],fill=(80,80,200))
    im.crop((180,180,1400,1450)).save('scratch/ways.png')
