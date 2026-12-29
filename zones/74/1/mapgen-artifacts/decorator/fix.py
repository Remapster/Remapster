import re,subprocess
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<path id="stair-[^>]*/>\n?','',s); open(p,'w').write(s)
t=open('scratch/stairs.py').read().replace('{x-11}','{x-7}').replace('{x+11}','{x+7}').replace('{y-11}','{y-7}').replace('{y+11}','{y+7}')
open('scratch/stairs.py','w').write(t)
exec(t)
for n,x,y,a in (('nw',832,960,'northwest-halls'),('ne',1088,960,'northeast-halls'),('sw',832,1216,'southwest-halls'),('se',1088,1216,'southeast-halls')):
    pts=[(-5,-10),(5,-10),(10,-5),(10,5),(5,10),(-5,10),(-10,5),(-10,-5)]
    d='M'+' L'.join(f'{x+i},{y+j}' for i,j in pts)+' Z'
    e=f'<path id="teleporter-{n}-base" data-layer="landmarks" class="rm-s-decoration" d="{d}"/><circle id="teleporter-{n}-pad" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="5"/>'
    r=subprocess.run(['./mgpy','svgq.py','add',a,e],capture_output=True,text=True); print(r.returncode,(r.stdout+r.stderr).strip())
