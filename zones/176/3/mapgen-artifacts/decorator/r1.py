import json,re
d=open('drawing.svg').read(); p='out/decor.svg'; s=open(p).read()
w=re.search(r'<path id="wall-26"[^>]* d="([^"]+)"',d).group(1)
assert 'water.pond-west-bed' not in s
s=s.replace('<g id="west-pool" data-name="West pool">\n','<g id="west-pool" data-name="West pool">\n<path id="water.pond-west-bed" data-layer="water" class="rm-f-pond" d="%s"/>\n'%w)
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p)); e=next(x for x in h if x['id']=='ponds')
def r(t,a,b):
    assert t.count(a)==1,a; return t.replace(a,b)
t=e['text']
t=r(t,'Six ponds, on purpose','Seven pond fills, on purpose')
t=r(t,'D-9, E-9,','two in D-9, E-9,')
t=r(t,'wall-21 to wall-25','wall-21 to wall-26')
t=r(t,'only the one in D-9','only the deep hollow in D-9')
t=r(t,"The dark ground east of the pond in D-9 stays floor, as the cartographer's west-shelf says.","In D-9 the full wall wall-10 stands between the two waters: the shallow bed on the east (wall-26, F006, west-bed) and the deep hollow, where an unseen wall runs.")
e['text']=t; json.dump(h,open(p,'w'),indent=2)
p='out/report.md'; t=open(p).read()
t=r(t,'# Sea Serpent Grotto, map 176/3: decorator, r0 of','# Sea Serpent Grotto, map 176/3: decorator, r1 of')
t=r(t,'- Six ponds are','- Seven pond areas are')
t=r(t,'those in E-9','the shallow bed east and south of it (new in r1, west-bed, F006), those in E-9')
t=r(t,'only the pond in D-9. The other five rest','only the deep hollow in D-9. The other six areas rest')
t=re.sub(r"- The cartographer's question west-shelf.*\n",'',t)
open(p,'w').write(t)
