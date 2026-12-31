import json,re
p='out/decor.svg';s=open(p,encoding='utf-8',newline='').read()
n,c=re.subn(r'<path id="spine\.way\.(?:west|east)"[^>]*/>\r?\n','',s);assert c==2
open(p,'w',encoding='utf-8',newline='').write(n)
p='out/handoff.json';h=json.load(open(p,encoding='utf-8'))
for e in h:
    if e['id']=='spine-way':
        e['text']="The way down to the ramp at I-8 runs more than 20 yalm below Drogaroga's Spine. The links of the crystal chain cross it on the map, and nothing marks the way under them: L-06 wants only the links there, and spine-way-ticks-out and F003 took the two dashed lines out."
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
