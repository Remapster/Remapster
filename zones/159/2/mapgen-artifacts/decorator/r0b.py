import json
p='out/labels.json'; d=json.load(open(p))
l=next(x for x in d['labels'] if x['id']=='exit.zone_line:z4fe')
l.pop('arrow',None); l['label']['offset']=[68.88,71.12]
l['note']="exits.json: the exit label compose generates (rid:z4fe>z4g5); no exit arrow, as the data marks that people only arrive here (E-09); moved near the cave's end, as no arrow leads to it now"
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
p='out/decor.svg'; s=open(p).read()
if 'one-way-arrival' not in s:
    k=.6;X,Y=627,1315
    u=f'<use id="one-way-arrival" href="#rm-one-way" data-layer="decorations" x="{X-44*k:.1f}" y="{Y-21*k:.1f}" width="{112*k:.1f}" height="{40*k:.1f}" transform="rotate(207 {X} {Y})"/>\n'
    a='</g>\n<g id="south" '; assert a in s
    s=s.replace(a,u+a)
open(p,'w').write(s)
