"""Builds out/drawing.svg: outline from the walkable floor, ledges by hand from the height map's banks."""
import json, re, sys
from shapely.geometry import shape, Polygon, LineString, Point, box
from shapely.ops import nearest_points
import xml.etree.ElementTree as ET
W=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
def P(s): return [tuple(int(v) for v in p.split(',')) for p in s.split()]
AREAS=[('nw-hall','Northwest Hall'),('ne-hall','Northeast Hall'),('sw-hall','Southwest Hall'),('se-hall','Southeast Hall'),
 ('north-tunnel','North Tunnel'),('north-link','North Link'),('west-cave','West Cave'),('east-tunnel','East Tunnel'),
 ('east-link','East Link'),('south-tunnel','South Tunnel'),('prison-tunnels','Prison Tunnels')]
# cuts where a tunnel meets a hall: a box each hall; the rest goes by the tunnel's own box
HB={'nw-hall':(835,780,946,946),'ne-hall':(974,780,1138,946),'sw-hall':(780,973,948,1082),'se-hall':(974,973,1202,1140)}
TB={'north-tunnel':(900,700,1050,800),'north-link':(930,850,990,880),'west-cave':(760,880,850,1000),
 'east-tunnel':(1100,900,1210,1010),'east-link':(1040,925,1070,995),'south-tunnel':(900,1050,1010,1140),
 'prison-tunnels':(1000,1100,1350,1330)}
# seams (straight, across the tunnel, in the wall's own direction)
SEAMS={'north-tunnel':['915,788 940,788','985,788 1000,788'],'north-link':['942,850 942,880','978,850 978,880'],
 'west-cave':['848,915 848,940','790,980 810,980'],'east-tunnel':['1134,915 1134,940','1134,980 1134,1002'],
 'east-link':['1045,942 1070,942','1045,980 1070,980'],'south-tunnel':['915,1070 940,1070','984,1070 1002,1070'],
 'prison-tunnels':['1110,1134 1130,1134','1198,1110 1198,1130']}
MAIN={
'nw-hall':['935,873 930,886 929,899 932,913 923,916 914,930 901,929 893,929 879,933 875,923 862,914 863,901 863,887 872,873 872,867 868,859 866,851',
 '882,866 878,856 875,847 871,841 864,835 863,827 861,815 876,805 877,796 886,798 893,800 902,800 914,798 923,812 932,813 929,823 928,842 933,854',
 '863,827 868,820 880,819 883,814 883,804 893,800','902,800 909,806 910,816 914,819 924,819 929,823',
 '929,899 924,909 912,910 909,914 908,924 901,929','863,901 870,909 880,909 883,914 883,924 893,929'],
'ne-hall':['985,855 988,847 991,836 990,823 988,813 997,812 1006,798 1011,797 1020,799 1030,799 1043,796 1045,805 1058,813 1057,827 1057,835 1057,845 1053,852 1050,861 1057,870 1065,870 1073,863 1094,864 1106,862 1115,876 1124,877 1121,888 1121,901 1123,911 1108,923 1107,932 1098,929 1079,928 1071,930 1066,933',
 '1047,935 1038,932 1030,929 1019,929 1007,931 997,916 988,915 988,910 991,899 992,886 987,874',
 '990,823 995,819 1006,819 1011,815 1011,805 1020,799','1030,799 1037,804 1037,814 1041,819 1051,819 1057,827',
 '1094,864 1101,869 1101,879 1106,883 1117,883 1121,888','1121,901 1115,909 1105,909 1101,913 1101,925 1098,929',
 '991,899 995,909 1006,909 1011,913 1011,923 1019,929',
 '1057,835 1047,844 1040,854 1037,862 1039,867 1048,874 1055,882 1062,883 1070,879'],
'sw-hall':['854,1053 867,1048 874,1048 887,1057 902,1056 909,1059 914,1058 923,1045 932,1043 929,1030 929,1018 931,1006 917,998 916,989 907,990 896,993 880,991 868,988 860,989 850,994 841,992 827,991 814,990 805,1003 796,1004 800,1019 800,1030 797,1039 811,1051 812,1060 823,1057 835,1056 842,1047 857,1042 867,1037',
 '800,1019 804,1011 814,1011 819,1008 819,999 827,991','907,990 909,1007 913,1011 923,1011 929,1018',
 '929,1030 925,1036 912,1037 909,1041 909,1049 902,1056','800,1030 805,1037 815,1037 819,1042 819,1053 823,1057'],
'se-hall':['1046,987 1040,991 1020,992 1007,988 1004,997 990,1006 991,1018 991,1031 988,1043 997,1044 1006,1058 1017,1056 1038,1057 1048,1050 1056,1050 1062,1056 1059,1067 1055,1075 1055,1085 1055,1091 1051,1105 1059,1108 1065,1113 1069,1126 1071,1129',
 '1111,1127 1104,1124 1098,1121 1082,1120 1077,1129',
 '1065,985 1070,988 1079,991 1092,991 1106,987 1108,997 1122,1006 1120,1018 1120,1027 1121,1036 1117,1044 1114,1054 1119,1062 1129,1062 1137,1055 1158,1055 1170,1053 1178,1068 1188,1069 1185,1081 1185,1094 1187,1104 1172,1114 1171,1124 1157,1120 1142,1120 1135,1122 1130,1125',
 '1055,1091 1059,1101 1070,1101 1075,1106 1075,1115 1082,1120','991,1031 995,1037 1006,1037 1011,1042 1011,1051 1017,1056',
 '991,1018 996,1011 1008,1010 1012,1005 1011,995 1020,992','1092,991 1101,994 1101,1006 1106,1011 1114,1011 1120,1018',
 '1158,1055 1165,1060 1165,1071 1170,1075 1180,1075 1185,1081','1185,1094 1180,1101 1169,1101 1164,1106 1165,1117 1157,1120',
 '1041,1042 1046,1037 1058,1037 1065,1044 1074,1051 1074,1056 1067,1066 1065,1072 1055,1085',
 '1120,1027 1112,1039 1106,1046 1101,1056 1103,1063 1112,1071 1121,1075 1130,1074 1134,1070'],
'north-tunnel':['980,746 983,739 985,732'],
'prison-tunnels':['1234,1189 1243,1190 1251,1184 1259,1173']}
WALLEND={ # ledge ends that lie on the wall: (area, line, end)
 ('nw-hall',0,0),('nw-hall',1,-1),('ne-hall',0,0),('ne-hall',0,-1),('ne-hall',1,0),('ne-hall',1,-1),
 ('se-hall',0,0),('se-hall',0,-1),('se-hall',1,0),('se-hall',1,-1),('se-hall',2,0),('se-hall',2,-1),
 ('north-tunnel',0,0),('prison-tunnels',0,0),('prison-tunnels',0,-1)}
# ends of the ways to other maps: (x or y of the end, axis), and the floor past them
ENDS={'west-cave':('y',894),'sw-hall':('x',767),'prison-tunnels':('x',1022)}

def clean(ring):
    pts=[(round(x),round(y)) for x,y in LineString(ring.coords).simplify(1.0).coords]
    out=[p for i,p in enumerate(pts) if i==0 or p!=pts[i-1]]
    return out if out[0]==out[-1] else out+[out[0]]
rings=[clean(r) for r in [W.exterior,*W.interiors]]
def insert(p,near=2):
    """the ring point next to p: an existing one within 2 px, or a new one on the ring"""
    best=min(((Point(p).distance(LineString(r)),i) for i,r in enumerate(rings)))
    r=rings[best[1]]; ln=LineString(r); s=ln.project(Point(p)); q=ln.interpolate(s)
    v=min(r,key=lambda a:Point(a).distance(q))
    if Point(v).distance(q)<=near: return v
    q=(round(q.x),round(q.y)); acc=0
    for i in range(len(r)-1):
        acc+=Point(r[i]).distance(Point(r[i+1]))
        if acc>=s: r.insert(i+1,q); return q
ledges={a:[P(s) for s in ls] for a,ls in MAIN.items()}
for a,i,e in sorted(WALLEND):
    q=insert(ledges[a][i][e]); print('end',a,i,ledges[a][i][e],'->',q); ledges[a][i][e]=q
# log bridges over the gullies (scratch/logs.py): the ledge line opens at the gully, its sides run under the log to the wall
logs=[]; hidden=[]
for L in json.load(open('scratch/logs.json')):
    x0,y0,x1,y1=map(round,L['box']); hor=L['hor']
    pocket_lo=L['lo'][2]<L['hi'][2]                      # the shorter run is the pocket at the wall
    g0,g1=map(round,(L['lo'] if pocket_lo else L['hi'])[:2])
    s0,s1=(y0,y1) if hor else (x0,x1)
    inn,out=(s1,s0) if pocket_lo else (s0,s1); away=-1 if pocket_lo else 1
    pt=lambda along,across:(along,across) if hor else (across,along)
    cutb=box(*pt(g0,min(inn,out)-1),*pt(g1,max(inn,out)+1)) if hor else box(min(inn,out)-1,g0,max(inn,out)+1,g1)
    cutb=cutb.union(box(*(pt(g0,inn-3)+pt(g1,inn+3))) if hor else box(inn-3,g0,inn+3,g1))
    a=min(HB,key=lambda n:box(*HB[n]).distance(Point(L['ref'])))
    ln=[l for l in ledges[a] if LineString(l).intersection(cutb).length>3]
    if len(ln)!=1: print('LOG',L['ref'],'lines',len(ln)); continue
    ln=ln[0]; rest=LineString(ln).difference(cutb); parts=list(getattr(rest,'geoms',[rest]))
    if len(parts)!=2: print('LOG',L['ref'],'parts',[p.length for p in parts])
    k=ledges[a].index(ln); new=[]
    for p in parts:
        c=[(round(x),round(y)) for x,y in p.coords]
        for e in (0,-1):
            q=c[e]
            if q in (ln[0],ln[-1]) : continue
            al=q[0] if hor else q[1]; ac=q[1] if hor else q[0]
            g=min((g0,g1),key=lambda v:abs(v-al))
            if abs(al-g)>3 or abs(ac-inn)>4: continue
            t=pt(g,inn)
            if len(c)>2 and Point(q).distance(Point(t))<=3: c[e]=t
            elif q!=t: c=[t]+c if e==0 else c+[t]
        c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
        new.append(c)
    ledges[a][k:k+1]=new
    for g in (g0,g1):
        hidden.append((a,[pt(g,inn),pt(g,out)]))
        w=insert(pt(g,out+3*away),.9)
        if Point(w).distance(Point(pt(g,out)))>=2.5: ledges[a].append([pt(g,out),w])
        if not any(pt(g,inn) in (l[0],l[-1]) for l in ledges[a]): print('OPEN',L['ref'],pt(g,inn))
    logs.append((a,[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]))
print('logs',len(logs))
seams=[]
for a,ls in SEAMS.items():
    for s in ls:
        c=LineString(P(s)); hits=[]
        for r in rings:
            g=LineString(r).intersection(c)
            hits+= [(p.x,p.y) for p in getattr(g,'geoms',[g]) if not p.is_empty]
        if len(hits)!=2: print('SEAM',a,s,hits); continue
        seams.append((insert(hits[0]),insert(hits[1])))
from shapely.ops import polygonize, unary_union
net=unary_union([LineString(r) for r in rings]+[LineString(s) for s in seams])
whole=Polygon(rings[0],rings[1:]); print('valid',whole.is_valid)
pieces=[p for p in polygonize(net) if whole.contains(p.representative_point())]
def area_of(p):
    best=max({**HB,**TB}.items(),key=lambda kv:box(*kv[1]).intersection(p).area/p.area-(0.001*box(*kv[1]).area/1e5))
    return best[0]
named={}
for p in pieces: named.setdefault(area_of(p),[]).append(p)
print({k:len(v) for k,v in named.items()})
# walls: ring edges by area, open at the ends
seamset={frozenset(s) for s in seams}
def open_edge(a,p,q):
    if a not in ENDS: return False
    ax,v=ENDS[a]; i=0 if ax=='x' else 1
    return abs(p[i]-v)<=2 and abs(q[i]-v)<=2
walls={}; ends={}
for a,ps in named.items():
    for p in ps:
        for r in [p.exterior,*p.interiors]:
            e=list(r.coords)[:-1]; e=[(int(x),int(y)) for x,y in e]; n=len(e)
            keep=[]
            for i in range(n):
                s=(e[i],e[(i+1)%n]); o=open_edge(a,*s)
                if o: ends.setdefault(a,[]).append(s)
                keep.append(not o and frozenset(s) not in seamset)
            if all(keep): walls.setdefault(a,[]).append(e+[e[0]]); continue
            st=next(i for i in range(n) if not keep[i]); cur=[]
            for k in range(1,n+1):
                i=(st+k)%n
                if keep[i]: cur=cur or [e[i]]; cur.append(e[(i+1)%n])
                elif cur: walls.setdefault(a,[]).append(cur); cur=[]
print('open ends',ends)
# traced ids: each line of mine takes the free traced id that runs longest along it
traced={}
for m in ET.parse('walls.svg').iter():
    i=m.get('id') or ''
    if not i.startswith('wall-t'): continue
    nums=[float(x) for x in re.findall(r'-?\d+\.?\d*',m.get('d') or m.get('points') or '')]
    traced[i]=LineString(list(zip(nums[::2],nums[1::2])))
allp=[(a,'w',l) for a in walls for l in walls[a]]+[(a,'l',l) for a in ledges for l in ledges[a]]
score=sorted(((t.intersection(LineString(l).buffer(2.5)).length,i,k) for k,(a,_,l) in enumerate(allp) for i,t in traced.items()),reverse=True)
got={}; used=set()
for s,i,k in score:
    if s<8 or k in got or i in used: continue
    got[k]=i; used.add(i)
num=0
def d(l): 
    c=l[0]==l[-1]
    return 'M'+' L'.join(f'{x} {y}' for x,y in (l[:-1] if c else l))+(' Z' if c else '')
CTX={ 'west-cave':'context','sw-hall':'context','prison-tunnels':'context'}
src=open('out/drawing.svg').read(); head=src[:src.index('</defs>')+7]
body=[]
for a,name in AREAS:
    body.append(f'<g id="{a}" data-name="{name}">')
    for j,p in enumerate(named.get(a,[])):
        num+=1
        dd=' '.join(d([(int(x),int(y)) for x,y in r.coords]) for r in [p.exterior,*p.interiors])
        body.append(f'<path id="floor-{num}" data-layer="floor-L0" class="rm-f-floor_field" fill-rule="evenodd" d="{dd}"/>')
    if a in ends:
        pts=[q for s in ends[a] for q in s]; ax,v=ENDS[a]; i=0 if ax=='x' else 1
        lo=min(pts,key=lambda q:q[1-i]); hi=max(pts,key=lambda q:q[1-i])
        far=lambda q:(q[0]-40,q[1]) if i==0 else (q[0],q[1]-40)
        num+=1
        body.append(f'<path id="floor-{num}" data-layer="context" data-covered="yes" class="rm-f-floor_field" d="{d([lo,hi,far(hi),far(lo),lo])}"/>')
    for k,(aa,kind,l) in enumerate(allp):
        if aa!=a: continue
        t=got.get(k)
        num+=1
        i=(t if kind=='w' else t.replace('wall-','ledge-')) if t else f"{'wall' if kind=='w' else 'ledge'}-{num}"
        body.append(f'<path id="{i}" data-layer="walls" class="rm-s-wall" d="{d(l)}"/>')
    for h,l in hidden:
        if h==a:
            num+=1; body.append(f'<path id="wall-{num}" data-layer="walls-hidden" class="rm-s-wall" d="{d(l)}"/>')
    for h,l in logs:
        if h==a:
            num+=1; body.append(f'<path id="floor-{num}" data-layer="floor-L1" class="rm-f-floor_built" d="{d(l)}"/>')
    body.append('</g>')
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(body)+'\n</svg>\n')
print('walls',sum(map(len,walls.values())),'ledges',sum(map(len,ledges.values())),'ids',len(got))
