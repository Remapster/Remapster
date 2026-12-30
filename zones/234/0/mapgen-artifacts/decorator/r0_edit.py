import json,re
p='out/decor.svg'; s=open(p).read()
def sub(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
sub('L1140,794 L1386,794','L1140,794 L1179,794 L1179,742 L1214,742 L1214,794 L1386,794',2)
old=re.search(r'id="auction-roof"[^>]*? d="([^"]*)"',s).group(1)
sub(old,'M993,1002 L991,985 L993,955 L998,942 L1006,926 L1016,918 L1036,917 L1048,920 L1075,922 L1115,922 L1128,920 L1140,917 L1160,918 L1170,926 L1179,942 L1184,955 L1185,985 L1183,1002 L1166,1010 L1150,1010 L1132,1019 L1112,1024 L1088,1026 L1064,1024 L1044,1019 L1026,1010 L1010,1010 Z',1)
sub('M1046,927 L1026,1010','M1048,920 L1026,1010',1)
sub('M1130,927 L1150,1010','M1128,920 L1150,1010',1)
t=''.join(f'<path id="stair-ore-{i}" data-layer="stairs" class="rm-s-stair" d="M1179,{y} L1195,{y}"/>\n' for i,y in enumerate((762,767,772,778,783,788),1))
a='<path id="block-armour"'; sub(a,t+a,1)
open(p,'w').write(s)
p='out/labels.json'; r=open(p).read(); d=json.loads(r)
l=next(x for x in d['labels'] if x['id']=='building.auction')
assert l['anchor']['map']==[1044,1008]
l['anchor']['map']=[1064,988]; l['label']['offset']=[-300,206]; l['leader']['points']=[[-206,206]]
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+('\n' if r.endswith('\n') else ''))
