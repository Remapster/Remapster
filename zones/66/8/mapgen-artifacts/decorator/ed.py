import re,sys
src=open('scratch/decor.start.svg').read()
trees=len(sys.argv)>1
add={}
def a(g,s): add.setdefault(g,[]).append(s)
def way(i,X,Y,rot):
    return f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{X-28.6:g}" y="{Y-13.65:g}" width="72.8" height="26" transform="rotate({rot} {X} {Y})"/>'
a('north-tunnels',way('drop-west',895.7,907,-90))
a('north-tunnels',way('drop-east',1151.5,907,-90))
a('north-tunnels','<circle id="jar-cell" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1155.5" cy="818" r="3.5"/>')
a('east-tunnel','<circle id="clay-jar" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="1289" cy="1154" r="3"/>')
if trees:
    for i,(g,x,y) in enumerate([('west-hall',868,1051),('middle-hall',977,996),('middle-hall',1057,990),('middle-hall',1016,1064),('east-hall',1166,996),('east-hall',1182,1054),('south-hall',1022,1182)],1):
        k=.9
        a(g,f'<use id="tree-{i}" data-layer="decorations" href="#rm-conifer" x="{x-16*k:g}" y="{y-54*k:g}" width="{32*k:g}" height="{56*k:g}"/>')
for g,l in add.items():
    src=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+''.join(s+'\n' for s in l),src)
open('out/decor.svg','w').write(src)
