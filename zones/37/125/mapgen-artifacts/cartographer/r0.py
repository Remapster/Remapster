p='out/drawing.svg'; s=open(p).read()
def after(i,new):
    global s
    k=s.index('\n',s.index(f'id="{i}"'))+1
    s=s[:k]+new+'\n'+s[k:]
f='  <path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'
after('wall-12',f%('wall-73','M1024,788 L1024,812'))
after('wall-24',f%('wall-74','M1024,1364 L1024,1388'))
open(p,'w').write(s)
