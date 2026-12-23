s=open('scratch/emit.py').read()
s=s.replace('''def add(area,layer,cls,c,kind,closed=False):
    c=[rd(p) for p in c]
''','''ALL=[]
def add(area,layer,cls,c,kind,closed=False):
    c=[rd(p) for p in c]
    if layer=='walls': ALL.append(LineString(c+(c[:1] if closed else [])))
''')
s=s.replace('''data-layer="{layer}" d="{d}"/>')
def poly''','''data-layer="{layer}" d="{d}"{"@J%d@"%(len(ALL)-1) if layer=="walls" else ""}/>')
def poly''')
s=s.replace("(R/'out/drawing.svg').write_text(out)",'''jo={}
for t,l in T:
    if t in used: continue
    b,i=max((l.intersection(a.buffer(3)).length,i) for i,a in enumerate(ALL))
    if b>.7*l.length: jo.setdefault(i,[]).append('wall-'+t)
out=re.sub('@J(\\\\d+)@',lambda m:(' data-joined="'+' '.join(jo[int(m[1])])+'"') if int(m[1]) in jo else '',out)
(R/'out/drawing.svg').write_text(out)''')
open('scratch/emit.py','w').write(s)
