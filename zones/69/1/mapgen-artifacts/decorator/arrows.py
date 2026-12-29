import re,sys
big=sys.argv[1]=='big'
f='out/decor.svg'; s=open(f).read()
s=re.sub(r'<use id="one-way\.[^\n]*\n','',s)
for area,i,x,y,r,hall in [("west-hall","west-hall",871,1026,180,1),("east-hall","east-hall",1088,1063,270,1),("south-west","south-west",978,1184,0,0),("east-hall","to-map-2",1198,1120,180,0)]:
    k=1 if hall and big else .65
    t=f' transform="rotate({r} {x} {y})"' if r else ''
    u=f'<use id="one-way.{i}" data-layer="decorations" href="#rm-one-way" x="{x-44*k:g}" y="{y-21*k:g}" width="{112*k:g}" height="{40*k:g}"{t}/>\n'
    s=re.sub(r'(<g id="%s"[^>]*>\n.*?)(</g>)'%area,lambda m:m[1]+u+m[2],s,count=1,flags=re.S)
open(f,'w').write(s)
