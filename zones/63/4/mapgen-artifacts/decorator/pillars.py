import re,subprocess
W="M883,1073 L892,1064 L901,1064 L911,1069 L914,1082 L912,1087 L901,1098 L884,1093 L880,1083 Z"
E="M958,1031 L963,1027 L969,1030 L977,1039 L971,1051 L965,1053 L961,1046 L955,1038 Z"
p='out/decor.svg'; s=open(p).read()
for i,d in(("lava-west",W),("lava-east",E)):
    def f(m):
        t=re.sub(r' d="([^"]*)"',lambda n:' fill-rule="evenodd" d="%s %s"'%(n[1],d),m[0]); return t
    s,n=re.subn(r'<path[^>]*id="%s"[^>]*>'%i,f,s); assert n==1
open(p,'w').write(s)
for i,d in(("pillar-west",W),("pillar-east",E)):
    subprocess.run(['./mgpy','svgq.py','add','lava-hall','<path id="%s" class="rm-s-decoration" data-layer="water" data-unreached="1" d="%s"/>'%(i,d)],check=True)
