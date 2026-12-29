from PIL import Image
import json
pts={1:[(1024,820),(832,1010),(832,1235),(1024,1040),(928,1300)],2:[(1024,1010),(960,1070),(896,860),(896,1240),(870,1375)],3:[(1024,850),(1024,1300),(1010,1075),(800,1000)],4:[(960,850),(960,985),(1010,1080),(896,1070),(960,1270)],5:[(1024,1000),(1000,1140),(985,1225)]}
import glob
for m,ps in pts.items():
    im=Image.open(f'maps/{m}/views/map-64-64-1984-1984-x1.png').convert('RGB')
    f=json.load(open(f'maps/{m}/walkable.geojson'))['features']
    print(m,[(p,'#%02x%02x%02x'%im.getpixel((p[0]-64,p[1]-64))) for p in ps]); print('  ',f[0]['properties'],len(f))
