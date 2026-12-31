p='out/drawing.svg'; s=open(p).read()
for n in ('wall-97','wall-98'): s=s.replace('id="auto"',f'id="{n}"',1)
open(p,'w').write(s)
