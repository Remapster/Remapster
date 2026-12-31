import re,json
s=open('decor.svg').read()
# hills, small towers, hand-drawn leaders of names that become signs (E-12)
s=re.sub(r'<use href="#rm-hill"[^>]*/>\n','',s)
s=re.sub(r'<(path|circle) id="(tower\.|leader\.z1f)[^>]*/>\n','',s)
def put(area,xml):
    global s
    i=s.index(f'<g id="{area}"'); j=s.index('\n',i)+1
    s=s[:j]+xml+'\n'+s[j:]
def st(id,href,fx,fy,ax,ay,w,h): return f'<use id="{id}" href="#rm-{href}" data-layer="landmarks" x="{fx-ax}" y="{fy-ay}" width="{w}" height="{h}"/>'
put('giwahb-watchtower',st('tower.giwahb','watchtower-aht-urhgan',784,609,23,49,46,51))
put('ghuluf-watchtower',st('tower.ghuluf','watchtower-aht-urhgan',432,1025,23,49,46,51))
put('eastern-watchtower',st('tower.eastern','watchtower-whitegate',1616,960,20,38,40,40))
put('judenah',st('tower.judenah','tower-aht-urhgan',1476,1296,27,117,54,120))
def arrow(id,X,Y,K,a): return f'<use id="{id}" href="#rm-one-way" data-layer="decorations" x="{X-44*K:.1f}" y="{Y-21*K:.1f}" width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({a} {X} {Y})"/>'
put('central-woods',arrow('drop.hollow-g9-south',830,1177,.45,-88)+'\n'+arrow('drop.hollow-g9-north-east',870,1087,.36,-62))
put('al-zahbi-road','<use id="banner" data-layer="decorations" href="#rm-banner-ahturhgan" x="1552" y="359" width="392" height="270.2"/>')
open('out/decor.svg','w').write(s)
d=json.load(open('labels.json')); L={l['id']:l for l in d['labels']}
def off(i,*o,**k): L[i]['label']['offset']=list(o); L[i]['label'].update(k)
def note(i,t): L[i]['note']+='; '+t
E='exit.zone_line:'
num='moved so that the line with the map numbers stands clear'
off(E+'z1f8',-35,-130); L[E+'z1fa']['anchor']['map']=[848,873]; off(E+'z1fa',146,21); off(E+'z1fc',-122,14); off(E+'z1f0',291,-22)
L[E+'z1f0']['leader']['points']=[[95,-35]]
off(E+'z1f2',255,141,wrap=320)
off(E+'z1f4',-123,-17); del L[E+'z1f4']['leader']
L[E+'z1f4']['note']=L[E+'z1f4']['note'].split('; moved out')[0]+'; stands between the five tunnels, in the type of a building, as the exit size fits nowhere there; no leader, as mg sets a sign at each tunnel (E-12)'
off(E+'z1fq',-81,81)
for k in ('z1f8','z1fa','z1fc','z1f0','z1f2','z1f4'): note(E+k,num)
def tower(i,x,y,cx,cy):
    l=L[i]; ax,ay=l['anchor']['map']; o=l['label']['offset']
    l['anchor']['map']=[x,y]; l['label']['offset']=[ax+o[0]-x,ay+o[1]-y]
tower('tower.giwahb-name',773,604,0,0); tower('tower.ghuluf-name',421,1017,0,0); tower('tower.judenah-name',1476,1280,0,0)
d['labels'].append({"id":"exit.aht-urhgan-whitegate","type":"exit","style":"label.exit","anchor":{"map":[1626,953]},
 "label":{"text":"Aht Urhgan\nWhitegate","offset":[1810-1626,1024-953],"align":"center","valign":"middle"},
 "leader":{"points":[],"shape":"straight","start":"dot","attach":"left"},"link":{"zone":50},
 "note":"feedback: whitegate-exit; brief: the way to Aht Urhgan Whitegate (50), door _1f0"})
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)
