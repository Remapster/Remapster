import json,re
out=[]
def st(n,ls):
    for i,(a,b,c,d) in enumerate(ls,1):
        out.append(f'<path id="stair-{n}-{i}" class="rm-s-stair" data-layer="stairs" d="M{a},{b} L{c},{d}"/>')
v=lambda xs:[(x,923.5,x,932.5) for x in xs]
h=lambda ys,a,b:[(a,y,b,y) for y in ys]
st('mouth',h(range(956,935,-5),987.5,996.5))
st('west',v(range(1000,1021,5)))
st('middle',v(range(1034,1080,5)))
st('east',v(range(1156,1177,5)))
st('north-low',h(range(923,902,-5),1179.5,1188.5))
st('north-high',h(range(889,840,-5),1179.5,1188.5))
ped=''
s=open('out/decor.svg').read()
s=re.sub(r'(<g id="cave"[^>]*>\n).*?(</g>)',lambda m:m[1]+ped+'\n'+m[2],s,flags=re.S)
s=re.sub(r'(<g id="corridor"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(out)+'\n'+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json'));l=d['labels'][0]
l['anchor']={'map':[1312,1216]}
l['arrow']={'angle':90.0,'gap':34,'length':80}
l['label'].update(align='center',offset=[12,168])
l['note']='gamemap: printed at (1324, 1384); arrow points south from the drawn mouth, as on the game map (exits.json has the zone line inside the bend)'
json.dump(d,open('out/labels.json','w'),indent=2)
