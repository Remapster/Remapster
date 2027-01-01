import re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<path id="basin\.rim" .*\n','',s)
def use(i,st,X,Y,k,ax,ay,w,h):
  return f'<use id="{i}" data-layer="decorations" href="#rm-{st}" x="{X-ax*k:g}" y="{Y-ay*k:g}" width="{w*k:g}" height="{h*k:g}"/>\n'
s=re.sub(r'<use id="tree\.conflux" .*\n',use('tree.conflux','tree',1235,1364,.9,22,50,44,52),s)
s=re.sub(r'<use id="bush\.conflux" .*\n',use('bush.conflux','bush-3',1250,1381,.9,16,23,32,25),s)
open(p,'w').write(s)
