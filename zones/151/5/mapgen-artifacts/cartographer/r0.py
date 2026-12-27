import re
p='out/drawing.svg'; s=open(p).read()
def d(i,new,cls=None):
    global s
    m=re.search(r'<path id="%s" [^>]*/>'%i,s); t=m.group(0)
    n=re.sub(r' d="[^"]*"',' d="%s"'%new,t)
    if cls: n=re.sub(r'class="[^"]*"','class="%s"'%cls,n)
    s=s.replace(t,n)
def get(i): return re.search(r'<path id="%s" [^>]* d="([^"]*)"'%i,s).group(1)
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%i,'',s); assert n==1,i
# garden: natural ground; the island and its bridge: laid
g=get('floor-1'); a=g.index('L1078,996'); b=g.index('L1102,988'); z=g.index(' Z M1053,985')
isl=g[a:b].strip(); trunk=g[z+3:]
d('floor-1',(g[:a]+g[b:z]+' Z'),'rm-f-floor_field')
new='<path id="floor-island" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="M1098,996 %s L1102,988 Z %s"/>\n'%(isl,trunk)
s=s.replace('<path id="floor-3"',new+'<path id="floor-3"')
# pond edges are the decorator's (S-04)
rm('wall-1'); rm('wall-2')
# west passage: F001, seam at the map's true end
d('wall-tba5cb','M991,1041 L980,1050 L966,1050')
d('wall-t3942e','M1008,1058 L990,1061 L956,1061')
d('floor-6','M966,1050 L960,1050 L960,1058 L966,1054 Z')
d('floor-4','M960,1050 L912,1050 L912,1061 L956,1061 L960,1058 Z')
d('wall-5','M966,1050 L960,1050'); rm('wall-6')
# ways past the edge: at least 32 px beyond the data (E-02)
d('floor-3','M1049,1082 L1049,1122 L1063,1122 L1063,1082 Z')
d('floor-5','M966,922 L926,922 L926,934 L966,934 Z')
# towers end on the wall they stand at (W-04)
for i,o,n in [('wall-3',',903',',902'),('wall-t81a5e',',903',',902'),('wall-t84049',',903',',902'),('wall-t3b418',',903',',902'),('wall-tad81f',',903',',902'),
  ('wall-t3f37a','967,','966,'),('wall-tfd1dd','967,','966,'),('wall-4','967,','966,'),('wall-td4f13','967,','966,'),('wall-ta5e47','1145,','1146,'),('wall-t010d3',',1081',',1082'),('wall-te44c1',',1081',',1082')]:
    d(i,get(i).replace(o,n))
# styles as in today's tokens
tok=dict(re.findall(r'^\.(\S+?)(\{.*\})$',open('style/tokens.css').read(),re.M))
s=re.sub(r'^\.(rm-\S+?)\{.*\}$',lambda m:'.'+m[1]+tok[m[1]],s,flags=re.M)
open(p,'w').write(s)
