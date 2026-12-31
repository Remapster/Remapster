import json,subprocess
st=json.load(open('style/stencils.json')); st=st.get('stencils',st)
run=lambda *a: subprocess.run(['./mgpy','svgq.py',*a],check=True)
run('rm','wood-bush-north-east','wood-bush-south-west','wood-bush-south')
# crop px of the texture (x-448, y-320): x, y, variant, scale, mirrored
B={'north-east':[(790,235,1,1,0),(905,270,2,1.08,1),(855,350,1,.94,1),(765,425,2,1,0),(815,480,3,1.05,0),(945,500,1,1.05,0),(975,585,2,.95,1),(890,565,3,1,1)],
'south-west':[(265,850,1,.95,1),(140,900,2,1.05,0),(330,900,2,1,0),(185,985,1,1.05,0),(255,1010,3,1,1)],
'south':[(435,1035,1,1,0),(530,990,2,.95,1),(660,985,1,1.06,1),(585,1050,3,1,0),(645,1080,2,1.05,0)]}
for g,l in B.items():
    for n,(x,y,v,k,m) in enumerate(l,1):
        s=st[f'bush-{v}']; w,h=s['size_px']; ax,ay=s['anchor_px']; x+=448;y+=320
        t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
        run('add','clearing',f'<use id="bush-{g}-{n}" data-layer="decorations" href="#rm-bush-{v}" x="{x-ax*k:.1f}" y="{y-ay*k:.1f}" width="{w*k:.1f}" height="{h*k:.1f}"{t}/>')
