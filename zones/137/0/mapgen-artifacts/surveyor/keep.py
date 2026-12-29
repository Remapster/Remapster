import re,json
from PIL import Image,ImageDraw,ImageFilter
g=json.load(open('walkable.geojson'))
S=8
im=Image.new('L',(512*S,512*S));d=ImageDraw.Draw(im)
for f in g['features']:
    if f['properties'].get('kind')!='walkable': continue
    c=f['geometry']['coordinates'];ps=[c] if f['geometry']['type']=='Polygon' else c
    for p in ps:
        d.polygon([(x*S,y*S) for x,y,*_ in p[0]],fill=255)
        for h in p[1:]: d.polygon([(x*S,y*S) for x,y,*_ in h],fill=0)
im=im.filter(ImageFilter.MaxFilter(9))
box={}
for l in open('scratch/meshes.txt'):
    m=re.match(r'(0:\d+) \| (\S+) .*?\| \[([^\]]+)\] \|',l)
    if not m or not m[2].startswith(('xa_','pl_')): continue
    b=[float(x) for x in m[3].split(',')]
    o=box.get(m[1],(m[2],b))[1]
    box[m[1]]=(m[2],[min(o[0],b[0]),min(o[1],b[1]),max(o[2],b[2]),max(o[3],b[3])])
ids=[i for i,(n,b) in box.items() if not im.crop([int(b[0]*S),int(b[1]*S),int(b[2]*S)+1,int(b[3]*S)+1]).getbbox()]
ids.sort(key=lambda s:int(s[2:]))
print(len(box),len(ids),{n:sum(box[i][0]==n for i in ids) for n in {box[i][0] for i in ids}})
json.dump({"op":"keep","ids":ids,"why":"terrain tiles with no walkable floor on them: the outer cliffs, the crater at G-5 and the plateau tops the game map draws"},open('scratch/keep.json','w'))
