import json,re
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
for g in ('beaucedine-exit','castle-exit'):
    s,n=re.subn(r'<g id="%s"[^>]*>.*?</g>\r?\n'%g,'',s,flags=re.S); assert n==1,g
open(p,'w',encoding='utf-8',newline='').write(s)
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
for e in h:
    if e['id']=='castle-gate':
        e['applies_to']['box']=[460,932,534,956]
        e['text']="Gone exit (table 2 and 3). The castle gate is a shut portcullis at x 526, so a built wall stands across it. The hall behind it, which nobody reaches here, is left out on purpose (E-11), though the texture map still shows it. Nothing belongs west of that wall: no stairs, exit label or arrow."
    elif e['id']=='tunnel-dead-end':
        e['text']=e['text'].replace('(table 3)','(table 4)')
    elif e['id']=='road-blocked':
        e['applies_to']['box']=[1324,1152,1444,1212]
        e['text']="Gone exit and gone ground (table 1 and 5). New rocks fill the road from x 1325 on, so the map's floor ends at a wall there. The road behind them, which nobody reaches here, is left out on purpose (E-11), though the texture map and partly the game map still show it. No stairs, exit label or arrow there."
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
