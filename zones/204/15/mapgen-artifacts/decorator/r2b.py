import re,json
dr=open('drawing.svg').read(); 
for f in ('out/decor.svg','scratch/draw.py'):
    s=open(f).read()
    for w,b in (('wall-48','nw'),('wall-49','ne'),('wall-50','se')):
        d=re.search(r'<path id="%s"[^>]* d="([^"]+)"'%w,dr).group(1)
        assert d.rstrip().endswith('Z'),d
        if f.endswith('svg'): s,n=re.subn(r'(id="water\.basin-%s"[^>]* d=")[^"]+'%b,lambda m:m.group(1)+d,s); print(b,d)
        else: s,n=re.subn(r"(pond\('basin-%s',')[^']+"%b,lambda m:m.group(1)+d,s)
        assert n==1
    open(f,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
h[0]['text']="The pond colour fills each whole basin, as the game map does, and follows the closed outlines wall-48, wall-49 and wall-50. The water surface in the data covers only the rounded inner end, about 12 px across; the rest of the basin has dry floor at -3.8 yalm in the data. This difference is known."
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; r=open(p).read()
r=r.replace("level of detail.\n\n","level of detail.\n- **Water**: the cartographer gave each basin a rounded inner end that reaches into the hall (F005). The water now follows these new outlines.\n\n",1)
r=r.replace('covers only the rim end','covers only the rounded inner end'); open(p,'w').write(r)
