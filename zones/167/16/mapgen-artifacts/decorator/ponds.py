import re,subprocess
t=open('drawing.svg').read()
names={'wall-t8c107':'pond.crossing-nw','wall-t3518d':'pond.crossing-ne','wall-t90e3c':'pond.crossing-south','wall-t2f6a2':'pond.hall-west-north','wall-1':'pond.hall-west-south','wall-2':'pond.hall-east-north','wall-3':'pond.hall-east-south','wall-4':'pond.lower-hall-north','wall-5':'pond.lower-hall-south','wall-ta947e':'pond.round','wall-tb1ba9':'pond.southeast','wall-te6c56':'pond.twin-west','wall-t92a88':'pond.twin-east'}
decor=set(re.findall(r'<g id="([^".]+)" data-name',open('out/decor.svg').read()))
for w,n in names.items():
    m=re.search(r'<path id="%s"[^>]* d="([^"]+)"'%re.escape(w),t)
    area=[g for g in re.findall(r'<g id="([^"]+)"',t[:m.start()]) if g in decor][-1]
    r=subprocess.run(['./mgpy','svgq.py','add',area,f'<path id="{n}" data-layer="water" class="rm-f-pond" d="{m[1]}"/>'],capture_output=True,text=True)
    print(w,area,n,r.returncode,(r.stdout+r.stderr).strip()[-200:])
