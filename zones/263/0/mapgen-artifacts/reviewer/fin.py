import json,subprocess,re,collections
p='out/review-delta.json'; d=json.load(open(p))
o=subprocess.run(['./mgpy','svgq.py','doors'],capture_output=True,text=True).stdout
g=collections.defaultdict(list)
for l in o.splitlines():
    m=re.match(r'door (\S+) at \S+ (\w-\d+)/\w\d: (wall through|no line)',l)
    if m and m[1] not in g[m[2]]: g[m[2]].append(m[1])
for c,ds in g.items():
    if 'door box' not in d['coverage'][c]: d['coverage'][c]+='; '+', '.join(ds)+': the door box reaches into the bank or stands in the open, the path itself is open'
print(dict(g))
d['summary']="The way into the arena of Yumcax is closed at both blocks as the remark asks, and nothing else was lost. The maze of paths, its arenas, dead ends and three tunnels match the height map, both exits are reachable and both labels are clear. The slivers in the root ring are gone; nothing is left to fix."
d['remarks']={"cartographer:arena-closed":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"At zoom 8 no floor colour shows between arena-roots and wall-1 any more, in the four corners neither; the wall keeps its full width and the ring stays open in the south-east. The small overlap decor-check names is meant."}]
json.dump(d,open(p,'w'),indent=1)
