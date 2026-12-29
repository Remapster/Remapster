"""North half by hand; the south half is the same turned by 180 degrees about (1024,1024)."""
import re
W='wall-t'
N=[("north-hall","North Hall",["963,771 1085,771 1085,829 1036,829 1036,864 1012,864 1012,829 963,829"],
 [("62722","34a9c","1020,864 1012,864 1012,829 963,829 963,771 1085,771 1085,829 1036,829 1036,864 1028,864")]),
("north-stairs","North Stairs",["1012,864 1036,864 1036,931 1012,931"],
 [("c7041","96cd5","1012,864 1012,931"),("0c306","ac6ea","1036,864 1036,931")]),
("north-chamber","North Chamber",["995,931 1053,931 1053,989 995,989"],
 [("7a8b9","2981d","1020,931 995,931 995,956"),("69368","5de00","1028,931 1053,931 1053,956"),("affdd","57334","995,964 995,989 1053,989 1053,964")]),
("west-passage","West Corridor",["948,948 995,948 995,972 972,972 972,995 948,995"],
 [("a1b63","30606","948,995 948,948 995,948"),("b14d0","0e6d7","995,972 972,972 972,995")]),
("west-chamber","West Chamber",["931,995 989,995 989,1053 931,1053"],
 [("f98c3","fbef0","931,1020 931,995 956,995"),("bf693","241f9","964,995 989,995 989,1053 931,1053 931,1028")]),
("west-hall","West Hall",["835,963 893,963 893,1012 931,1012 931,1036 893,1036 893,1085 835,1085"],
 [("71049","c6c58","931,1036 893,1036 893,1085 835,1085 835,963 893,963 893,1012 931,1012")]),
("north-east-passage","North-East Corridor",["1053,948 1076,948 1076,925 1100,925 1100,972 1053,972"],
 [("25114","3845c","1053,948 1076,948 1076,925"),("de48c","9e4b7","1100,925 1100,972 1053,972")]),
("north-east-chamber","North-East Chamber",["1059,867 1117,867 1117,925 1059,925"],
 [("cf05a","ea2a5","1084,925 1059,925 1059,867 1117,867 1117,925 1092,925")]),
]
def turn(s): return ' '.join('%d,%d'%(2048-int(a),2048-int(b)) for a,b in (p.split(',') for p in s.split()))
sw={'north':'south','west':'east','east':'west','North':'South','West':'East','East':'West'}
def name(s): return re.sub('north|west|east|North|West|East',lambda m:sw[m[0]],s)
out=[]
for half in (0,1):
  for g,n,fl,ws in N:
    f=turn if half else str
    if half: g,n=name(g),name(n)
    out.append(f'<g id="{g}" data-name="{n}">')
    for i,p in enumerate(fl): out.append(f'<polygon id="floor-{sum(1 for x in out if "<polygon" in x)+1}" class="rm-f-floor_built" data-layer="floor-L0" points="{f(p)}"/>')
    for a,b,p in ws: out.append(f'<path id="{W}{b if half else a}" class="rm-s-wall_built" data-layer="walls" data-trace="halls" d="M{f(p).replace(" "," L")}"/>')
    out.append('</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
s=s[:s.index('</defs>')+7]+'\n</svg>\n'   # canvas and styles only: the placed drawing holds the last round's groups
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
