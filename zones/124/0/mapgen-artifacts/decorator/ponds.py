import re,subprocess,json
d=open('drawing.svg').read()
P=[(76,'jungle','f8'),(77,'jungle','e9'),(78,'jungle','h9'),(79,'jungle','i11'),(80,'jungle','k10-north-west'),(81,'jungle','k10-north-east'),
(242,'caves','i8'),(245,'caves','i9'),(240,'caves','k11'),(246,'caves','j11')]
for n,g,name in P:
    p=re.search(r'id="wall-%d"[^>]* d="([^"]+)"'%n,d).group(1)
    print(subprocess.run(['./mgpy','svgq.py','add',g,f'<path id="water-pond-{name}" data-layer="water" class="rm-f-pond" d="{p}"/>'],capture_output=True,text=True))
p='out/handoff.json';h=json.load(open(p))
h.append({"id":"hollow-ponds","for":["reviewer"],"text":"The ten hollows with water (hollows-with-water, W-12) are filled with the pond colour, rm-f-pond, each up to the cartographer's outline: wall-76 to wall-81, wall-240, wall-242, wall-245 and wall-246. They have no arrow. They are no pits, and the 3D view does not show their water. The four small round holes beside the caves, wall-65 to wall-68, stay unfilled by me."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
