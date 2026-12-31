import re,json
p='out/decor.svg'; s=open(p,encoding='utf-8').read()
css=open('style/tokens.css',encoding='utf-8').read().strip()
s,n=re.subn(r'(<style id="rm-tokens">\n).*?(\n</style>)',lambda m:m[1]+css+m[2],s,flags=re.S); assert n==1
for g in('round-hall','southwest-wing'):
    s,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S); assert n==1
W={'north-wing':[('red',992,928,0),('purple',1136,864,1),('white',1136,928,1)],
 'west-wing':[('purple',864,912,0),('white',928,912,0),('blue',928,1056,1)],
 'east-wing':[('green',1120,992,1),('white',1120,1136,0),('purple',1184,1136,0)]}
for g,l in W.items():
    t=''.join(f'<use id="wave-{g[0]}-{c}" data-layer="decorations" href="#rm-wave-{c}" x="{x-13}" y="{y-10}" width="26" height="20"'+(f' transform="rotate(90 {x} {y})"' if r else '')+'/>\n' for c,x,y,r in l)
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m[1]+t,s); assert n==1
open(p,'w',encoding='utf-8').write(s)
json.dump({"labels":[],"units":"px"},open('out/labels.json','w'),indent=2)
