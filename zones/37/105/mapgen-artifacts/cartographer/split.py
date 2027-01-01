from pathlib import Path
p=Path(__file__).resolve().parent.parent/'out/drawing.svg'
s=p.read_text()
for n,dx in ((1,0),(2,320)):
    f=lambda pts:' L'.join(f'{x+dx},{y}' for x,y in pts)
    a=[(827,1160),(810,1160),(771,1228),(795,1269),(821,1254),(828,1266)]
    b=[(802,1281),(824,1320),(904,1320),(926,1281)]
    c=[(900,1266),(907,1254),(933,1269),(957,1228),(918,1160),(901,1160)]
    old=f'd="M{f(a+b+c)}"/>'
    assert s.count(old)==1
    new=f'd="M{f(a)} M{f(c)}"/>\n<path id="wall-{n}05" class="rm-s-wall_built" data-layer="walls" data-unreached="1" d="M{f([a[-1]]+b+[c[0]])}"/>'
    assert f'id="wall-{n}05"' not in s
    s=s.replace(old,new)
p.write_text(s)
