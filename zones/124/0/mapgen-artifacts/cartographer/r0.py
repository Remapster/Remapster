import json,re
s=open('out/drawing.svg').read()
d=lambda i:re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s).group(1)
P=lambda t:[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',t)]
for a,b in [('120','76'),('135','77'),('197','78'),('159','79'),('176','80'),('171','81')]:
    w,o=P(d('wall-'+a)),P(d('wall-'+b)); e=set()
    for x,y in zip(o,o[1:]+o[:1]): e|={(x,y),(y,x)}
    print(a,b,'on outline:',all(z in e for z in zip(w,w[1:])), 'closed',d('wall-'+b)[-1])
    trail=[P(m)for m in re.findall(r'class="rm-s-trail"[^>]* d="([^"]*)"',s)]
    print('  dashed ends on it:',[q for t in trail for q in (t[0],t[-1]) if q in o])
for f in json.load(open('stops.geojson'))['features']:
    g=f['geometry']; c=g['coordinates']
    while isinstance(c[0][0],list): c=c[0]
    if any((1190<x<1210 and 1060<y<1090) or (1318<x<1340 and 1348<y<1376) for x,y,*_ in c): print(f['properties'],c)
