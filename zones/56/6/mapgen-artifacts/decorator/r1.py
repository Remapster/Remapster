import re,sys
P='out/decor.svg';s=open(P).read()
for i in range(1,5): s=re.sub(rf'(id="water-{i}" class=)"rm-f-water"',r'\1"rm-f-pond"',s)
s=re.sub(r'<use id="drop-.*\n','',s)
b=''
for a in sys.argv[1:]:
    n,x,y,r=a.split(',');x,y=int(x),int(y)
    b+=f'<use id="drop-{n}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({r} {x} {y})"/>\n'
s=re.sub(r'(<g id="cavern".*?)(</g>)',lambda m:m[1]+b+m[2],s,flags=re.S)
open(P,'w').write(s)
