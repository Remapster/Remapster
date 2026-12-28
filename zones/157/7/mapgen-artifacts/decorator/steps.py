import subprocess
R=[((1018,764),(1028,774),(1,-1)),((1210,828),(1220,838),(1,-1)),((838,1220),(828,1210),(-1,1)),((1210,1220),(1220,1210),(1,1))]
for n,(a,b,d) in enumerate(R,1):
    for i,k in enumerate((4,7,10),1):
        subprocess.run(['./mgpy','svgq.py','add','warp-platforms',f'<line id="platform-{n}-step-{i}" data-layer="stairs" class="rm-s-stair" x1="{a[0]+k*d[0]}" y1="{a[1]+k*d[1]}" x2="{b[0]+k*d[0]}" y2="{b[1]+k*d[1]}"/>'],check=True)
