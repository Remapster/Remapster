import json,re
ids=set(json.load(open('findings.json'))['findings'][0]['ids'])
for f in('drawing.svg','preview/map.svg'):
    s=open(f).read()
    got={m.group(1) for t in re.findall(r'<path[^>]*>',s) if 'data-unreached' in t and (m:=re.search(r' id="([^"]+)"',t))}
    print(f,len(got),got==ids)
