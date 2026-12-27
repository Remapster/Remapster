import json
p='scratch/build.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("'951,1138 973,1138',","");r(",'1011,1165 1037,1165'","")
r("def cart(","""for n,q in(('west.a','951,1139 955,1139'),('west.b','967,1139 973,1139'),('east.a','1011,1165 1016,1165'),('east.b','1032,1165 1037,1165')):
    a,b=q.split(); add('south-half','signgate.'+n,'decorations','rm-s-detail',f'M{a} L{b}')
def cart(""")
r("add('north-half','awning','decorations',D,'M989,755 L1018,755 L1018,765 L1006,765 L1000,760 Z')","add('north-half','crates.north','decorations','rm-f-paper rm-s-detail',rect(1001,759,1014,766))")
open(p,'w').write(s)
json.dump([
{"id":"F001","reply":"fixed","text":"Right, both are open sign gates. The two lines are gone. Each gate now has only a short piece at each post, with the way through open between them.","changed":["rope.5","rope.6","signgate.west.a","signgate.west.b","signgate.east.a","signgate.east.b"]},
{"id":"F003","reply":"fixed","text":"Right, the slant was the cut of the street trim. The roof is gone. A small plain box stands for the crates and barrels under it, clear of the wall lines.","changed":["awning","crates.north"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';t=open(p).read()
a="the ropes and sign gates beside the south building, three shop counters, the wooden roof in the north corner, crates on the low quay,"
assert a in t
t=t.replace(a,"the ropes and the posts of the sign gates beside the south building, three shop counters, crates in the north corner and on the low quay,").replace("the counters, roof, crates and carts","the counters, crates and carts")
t+='''
## Round r2

- F001: fixed. The two sign gates beside the south building are open, with a short piece at each post.
- F003: fixed. The roof in the north corner is gone, and a small box stands for the crates under it.
- The floorplan's longer parapets beside the two flights on the raised blocks: looked at, the steps still fit.
'''
open(p,'w').write(t)
