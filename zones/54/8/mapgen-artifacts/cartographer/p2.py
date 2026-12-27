p='scratch/draw.py';s=open(p).read()
i=s.index('rooms=[');j=s.index("t=open('drawing.svg')")
s=s[:i]+'''# r1, F001: only the fronts are solid; back walls and partitions are covered lines, in short pieces
rooms=[el('floor-8',R,'interiors','M974,1008 L974,1002 M978,1002 L980,1002 M984,1002 L986,1002 M990,1002 L992,1002 L992,1008',' data-sub-area="579"'),
el('floor-9',R,'interiors','M973,1040 L973,1046 L975,1046 M979,1046 L981,1046 M985,1046 L987,1046 M990,1046 L992,1046 L992,1040',' data-sub-area="579"')]
n=6
for xs,yb,yf in (((974,980,986,992),1008,1002),((973,979,985,992),1040,1046)):
    for k in range(3):
        rooms.append(el(f'wall-{n}',NB,'walls-hidden',f'M{xs[k]},{yb} L{xs[k+1]},{yb}'));n+=1
    for x in xs[1:3]:
        rooms.append(el(f'wall-{n}',NB,'walls-hidden',f'M{x},{yb} L{x},{yf}'));n+=1
'''+s[j:]
open(p,'w').write(s)
