import json
def lerp(a,b,t): return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
arena=['<path id="platform" data-layer="landmarks" class="rm-s-building" d="M671,921 L660,868 L626,830 L576,814 L524,825 L486,860 L470,910 L480,961 L515,999 L565,1015 L616,1005 L656,967"/>',
'<circle id="platform-ring" data-layer="landmarks" class="rm-s-detail" cx="571" cy="915" r="73"/>',
'<path id="platform-rail-north" data-layer="landmarks" class="rm-s-detail" d="M671,921 L713,936"/>',
'<path id="platform-rail-south" data-layer="landmarks" class="rm-s-detail" d="M656,967 L698,982"/>']
n=8
for i in range(n):
    t=(i+.5)/n if i else 0.03
    a=lerp((671,921),(713,936),i/(n-1)); b=lerp((656,967),(698,982),i/(n-1))
    arena.append(f'<path id="platform-step-{i+1}" data-layer="stairs" class="rm-s-stair" d="M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}"/>')
cor=[]
for f,(a0,b0,a1,b1) in {'west':((1234,1087),(1209,1165),(1270,1099),(1245,1177)),'east':((1322,1116),(1297,1194),(1358,1127),(1333,1205))}.items():
    for i in range(8):
        a=lerp(a0,a1,i/7); b=lerp(b0,b1,i/7)
        cor.append(f'<path id="steps-{f}-{i+1}" data-layer="stairs" class="rm-s-stair" d="M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}"/>')
s=open('out/decor.svg').read()
for g,name,items in (('arena','Arena',arena),('corridor','Corridor',cor)):
    h=f'<g id="{g}" data-name="{name}">\n'; assert h+'</g>' in s
    s=s.replace(h+'</g>',h+'\n'.join(items)+'\n</g>')
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json')); l=d['labels'][0]
l['arrow'].update(gap=244,length=60)
l['label'].update(offset=[322,86],wrap=180)
l['note']+="; moved clear of the door (handoff east-door), the arrow starts where the drawn way ends, wrapped to stay inside the frame"
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)
