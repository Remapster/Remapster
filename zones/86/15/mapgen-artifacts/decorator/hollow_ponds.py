import re
d=open('drawing.svg').read(); s=open('out/decor.svg').read()
P={ # closed outline, then the shores that get an edge as (first point, last point); None = whole outline
'cavern-north':("982,967 985,965 990,964 995,963 1000,963 1004,965 1007,968 1009,972 1009,976 1007,980 1004,984 1001,986 998,987 996,985 995,982 995,979 994,977 992,975 990,975 988,977 987,980 985,980 982,978 981,975 980,972 980,969",None),
'cavern-south':("1006,995 1009,994 1013,994 1017,995 1020,998 1021,1002 1020,1006 1017,1009 1013,1010 1010,1008 1007,1004 1005,1001 1004,998",None),
'north-tunnel':("996,859 998,854 1001,850 1005,848 1008,852 1007,857 1005,861 1004,864 998,862",[("996,859","1005,848"),("1008,852","1004,864")]),
'southwest-tunnel':("937,1116 941,1118 944,1119 947,1121 949,1126 950,1132 949,1138 938,1142 937,1136 934,1131 931,1127 932,1125",[("937,1116","949,1138"),("938,1142","931,1127")]),
'east-tunnel':("1290,947 1291,940 1291,934 1292,930 1294,927 1297,925 1301,923 1303,925 1309,934 1306,939 1303,944 1302,950",[("1290,947","1301,923"),("1309,934","1302,950")]),
'far-east-tunnel':("1312,981 1317,978 1322,976 1326,973 1329,979 1327,983 1323,986 1319,987",[("1312,981","1326,973"),("1329,979","1319,987")]),
}
floors=[]
for m in re.findall(r'id="floor-\d+"[^>]*? d="([^"]+)"',d):
    for sub in m.split('M')[1:]: floors.append(re.findall(r'\d+,\d+',sub))
def infloor(run):
    for f in floors:
        n=len(f)
        for g in (f,f[::-1]):
            for i in range(n):
                if [g[(i+k)%n] for k in range(len(run))]==run: return True
    return False
out=''
for n,(pts,edges) in P.items():
    p=pts.split(); i=f'pond-{n}'
    assert f'id="{i}"' not in s
    out+=f'<path id="{i}" data-layer="water" class="rm-f-pond" d="M{" L".join(p)} Z"/>\n'
    runs=[p] if edges is None else [p[p.index(a):p.index(b)+1] for a,b in edges]
    for k,r in enumerate(runs,1):
        print(n,k,'on the floor outline:',infloor(r))
        suffix='' if len(runs)==1 else f'-{k}'
        out+=f'<path id="{i}-edge{suffix}" data-layer="water" class="rm-s-water_edge" d="M{" L".join(r)}{" Z" if edges is None else ""}"/>\n'
a='<path id="stair-southwest-1"'
assert s.count(a)==1
open('out/decor.svg','w').write(s.replace(a,out+a))
