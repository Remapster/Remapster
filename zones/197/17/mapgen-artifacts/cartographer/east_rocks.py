# from the placed drawing.svg: east way as remark round-chamber-whole gives it, and the free rocks (W-08)
import json,re,math
s=open('drawing.svg').read()
def one(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
N='1290,1048 1297,1047 1304,1045 1314,1049 1322,1050'.split()
S='1290,1062 1298,1060 1306,1062 1314,1063 1322,1062'.split()
L=lambda p:' '.join('L'+x for x in p)
one('L1280,1063 L1280,1049 L1257,1048','L1280,1063 '+L(S)+' '+L(N[::-1])+' L1280,1049 L1257,1048')
one('L1266,1059 L1280,1063"/>','L1266,1059 L1280,1063 '+L(S)+'"/>')
one('d="M1280,1049 L1257,1048','d="M'+N[-1]+' '+L(N[-2::-1])+' L1280,1049 L1257,1048')
s,n=re.subn(r'<path id="floor-2"[^>]*/>\n','',s); assert n==1
def ar(p): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))/2
def dist(p,a,b):
    l=math.dist(a,b)
    return math.dist(p,a) if l==0 else abs((b[0]-a[0])*(a[1]-p[1])-(a[0]-p[0])*(b[1]-a[1]))/l
def rdp(p,e):
    if len(p)<3: return p
    i=max(range(1,len(p)-1),key=lambda i:dist(p[i],p[0],p[-1]))
    return rdp(p[:i+1],e)[:-1]+rdp(p[i:],e) if dist(p[i],p[0],p[-1])>e else [p[0],p[-1]]
rocks=[]
for f in json.load(open('reachable.geojson'))['features']:
    g=f['geometry']
    if f['properties']['level']: continue
    for p in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
        for h in p[1:]:
            if 100<abs(ar(h))<1000:
                h=h[:-1]; k=max(range(len(h)),key=lambda i:math.dist(h[i],h[0]))
                q=rdp(h[:k+1],1.3)[:-1]+rdp(h[k:]+h[:1],1.3)[:-1]
                o=[]
                for a in q:
                    a=(round(a[0]),round(a[1]))
                    if not o or math.dist(a,o[-1])>=2.5: o.append(a)
                if math.dist(o[0],o[-1])<2.5: o.pop()
                rocks.append(('ring',o))
# the two the walker data has no hole for, read from views straight down
rocks.append(('middle-chamber',[(1080,1001),(1085,1003),(1090,1003),(1092,1008),(1090,1012),(1085,1012),(1084,1017),(1080,1018),(1078,1013),(1076,1008),(1077,1003)]))
rocks.append(('west-tunnels',[(648,877),(654,877),(658,881),(658,886),(656,890),(652,894),(648,892),(647,887),(642,885),(642,880),(646,880)]))
outer_sign=ar([tuple(map(int,x.split(','))) for x in re.findall(r'\d+,\d+',re.search(r'id="floor-1".*?d="(.*?) Z',s).group(1))])
hole=''
for i,(g,o) in enumerate(rocks,1):

    d='M'+' L'.join(f'{x},{y}' for x,y in o)+' Z'; hole+=' '+d
    m=re.search(rf'<g id="{g}".*?(?=</g>)',s,re.S)
    s=s[:m.end()]+f'<path id="wall-{i}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n'+s[m.end():]
m=re.search(r'id="floor-1".*?(?="/>)',s,re.S); s=s[:m.end()]+hole+s[m.end():]
hn='1322,1050 1322,1047 1343,1047 1347,1052 1349,1052'.split(); hs='1322,1062 1322,1065 1343,1065 1347,1060 1349,1060'.split()
arc='A27,27 0 1 1 1349,1060'
one('</svg>',f'''<g id="east-chamber" data-name="East hall and round chamber">
<path id="floor-4" class="rm-f-floor_built" data-layer="floor-L0" d="M{hn[0]} {L(hn[1:])} {arc} {L(hs[-2::-1])} Z"/>
<path id="wall-19" class="rm-s-wall_built" data-layer="walls" d="M{hn[0]} {L(hn[1:])} {arc} {L(hs[-2::-1])}"/>
</g>
</svg>''')
open('out/drawing.svg','w').write(s)
