import json,re
from shapely.geometry import LineString,Point
from shapely.ops import nearest_points
s=open('out/drawing.svg').read()
W={}
for m in re.finditer(r'<path id="((?:wall|ledge)-[^"]+)"[^>]*? d="([^"]+)"',s):
    p=[tuple(map(float,a.split(','))) for a in re.findall(r'-?[\d.]+,-?[\d.]+',m[2])]
    if m[2].strip().endswith('Z'): p.append(p[0])
    W[m[1]]=LineString(p)
t=[r['text'] for r in json.load(open('cartographer.feedback.json'))['remarks'] if r['id']=='wood-edge-walls'][0]
t=t.split('Points in px:')[1]
for m in re.finditer(r'\((\d+)\) ([A-Z]-\d+): (.*?)(?=; \(\d+\) [A-Z]|$)',t,re.S):
    for part in m[3].split('and at the tunnel'):
        p=[tuple(map(int,a)) for a in re.findall(r'\((\d+),(\d+)\)',part)]
        out=[]
        for e in (p[0],p[-1]):
            d,n=min((W[k].distance(Point(e)),k) for k in W)
            q=nearest_points(W[n],Point(e))[0]
            out.append(f'{e}->{n} d={d:.1f} at({q.x:.0f},{q.y:.0f})')
        print(m[1],m[2],len(p),*out)
