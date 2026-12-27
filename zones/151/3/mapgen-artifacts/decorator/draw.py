import re
p='out/decor.svg'; s=open(p).read()
css=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+'\n'+css+'\n'+m[2],s,flags=re.S)
s=s.replace('class="rm-f-pond" cx','class="rm-f-pond rm-s-water_edge" cx')
def fl(name,ls):
    return ''.join(f'<path id="stairs.{name}-{i}" data-layer="stairs" class="rm-s-stair" d="M{a},{b} L{c},{d}"/>\n' for i,(a,b,c,d) in enumerate(ls,1))
w=fl('west',[(x,1114,x,1126) for x in range(836,887,5)])
so=fl('south-a',[(x,1306,x,1318) for x in range(1085,1064,-5)])+fl('south-b',[(1050,y,1062,y) for y in range(1321,1367,5)])+fl('south-c',[(x,1370,x,1382) for x in range(1048,1024,-5)])
s=s.replace('data-name="West Passage">\n','data-name="West Passage">\n'+w).replace('data-name="South Passage">\n','data-name="South Passage">\n'+so)
open(p,'w').write(s)
