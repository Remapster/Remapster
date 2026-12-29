import re,subprocess
d=open('drawing.svg').read()
wall=lambda n:re.search(rf'id="{n}".*? d="([^"]+)"',d).group(1)
P={'northeast':('wall-1','1242,889 1232,893 1222,885 1220,872 1220,870','1224,870'),
'south':('wall-2','1030,1112 1027,1103 1036,1093 1050,1093',''),
'northwest':('wall-3','950,932 952,941 948,947 941,951 934,948','')}
for n,(w,s,x) in P.items():
    sh=s.split();W=wall(w)
    rest=[p for p in sh+x.split() if not W.endswith(p)]
    for i,c,p in((f'pond-{n}','rm-f-pond',W+' L'+' L'.join(rest)+' Z'),(f'pond-{n}-edge','rm-s-water_edge','M'+' L'.join(sh))):
        subprocess.run(['./mgpy','svgq.py','add','side-caves',f'<path id="{i}" data-layer="water" class="{c}" d="{p}"/>'],check=True)
