import re
d=open('drawing.svg').read(); o=open('out/decor.svg').read()
groups=re.findall(r'<g id="([^"]+)"[^>]*>(.*?)</g>',d,re.S)
n=0
C={'ledge-1':(576,771),'ledge-2':(1472,771),'ledge-3':(576,1021),'ledge-4':(1472,1021),'ledge-5':(748,684),'ledge-6':(1300,1236),'ledge-7':(1300,684),'ledge-8':(748,1236)}
for g,b in groups:
    s=''
    for i,p in re.findall(r'<path id="([^"]+)"[^>]*data-layer="walls"[^>]* d="([^"]+)"',b):
        if p.endswith('Z'):
            n+=1; s+=f'<path id="basin-{n}" data-layer="water" class="rm-f-pond" d="{p}"/>\n'
        if False:
            s+=f'<circle id="teleporter-pad-{i[-1]}" data-layer="landmarks" class="rm-s-decoration" cx="{C[i][0]}" cy="{C[i][1]}" r="9"/>\n'
    o=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+s+m[2],o,flags=re.S)
print(n); open('out/decor.svg','w').write(o)
