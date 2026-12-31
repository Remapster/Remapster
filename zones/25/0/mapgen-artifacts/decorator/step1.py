import re,json
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'<use id="(?:hill|mountain)-\d+"[^>]*href="#rm-(?:hill|mountain)"[^>]*/>\n','',s); print('hills out',n, len(re.findall('#rm-(?:hill|mountain)"',s)))
s,n=re.subn(r'<path id="ravine-ground"[^>]*/>\n','',s); print('ravine',n)
i=s.index('707,1359'); print(s[i-120:i+120])
new=re.search(r'L737,1356.*?688,1380',open('drawing.svg').read())
print(new and new[0])
if new:
    s,n=re.subn(r'L737,1356.*?688,1380',new[0],s,count=1); print('sea',n)
open(p,'w').write(s)
L=json.load(open('out/labels.json'))
note='feedback: riverne-exit-names; brief: exits to Riverne - Site %s, zone %d; one arrow for both, on the A01 name'
a={"id":"exit.riverne-a01","type":"exit","style":"label.exit","link":{"zone":30},"anchor":{"map":[482,804]},
 "arrow":{"angle":176,"gap":0,"length":82},
 "label":{"text":"Riverne - Site #A01","offset":[-387,64],"align":"left","valign":"middle","wrap":420},"note":note%('#A01',30)}
b={"id":"exit.riverne-b01","type":"exit","style":"label.exit","link":{"zone":29},"anchor":{"map":[482,804]},
 "label":{"text":"Riverne - Site #B01","offset":[-387,116],"align":"left","valign":"middle","wrap":420},"note":note%('#B01',29)}
L['labels']=[l for l in L['labels'] if l['id'] not in(a['id'],b['id'])]+[a,b]
json.dump(L,open('out/labels.json','w'),indent=2,ensure_ascii=False)
