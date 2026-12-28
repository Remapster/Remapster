import re,json
p='out/drawing.svg'; s=open(p).read()
def sub(i,new):
    global s
    s,n=re.subn(r'<\w+ id="%s"[^>]*/>'%i,lambda m:new,s); assert n==1,i
print(re.findall(r'<[^>]*id="(?:floor-5|wall-7|wall-8|wall-tcdd6d)"[^>]*>',s))
sub('wall-tcdd6d','<polygon id="wall-tcdd6d" data-layer="walls" class="rm-s-wall_built" points="1011,995 1101,995 1101,1117 1011,1117"/>')
sub('wall-7','<polyline id="wall-7" data-layer="walls" class="rm-s-wall_built" data-unreached="1" points="1027,1117 1027,1214"/>')
sub('wall-8','<polyline id="wall-8" data-layer="walls" class="rm-s-wall_built" data-unreached="1" points="1049,1117 1049,1182 1039,1182 1039,1214"/>')
sub('floor-5','<path id="floor-5" data-layer="floor-L1" class="rm-f-floor_field" fill-rule="evenodd" d="M1011,995 L1101,995 L1101,1117 L1011,1117 Z M1040,1008 L1040,1040 L1072,1040 L1072,1008 Z"/>\n<path id="floor-9" data-layer="floor-L1" class="rm-f-floor_field" d="M1027,1117 L1049,1117 L1049,1182 L1039,1182 L1039,1214 L1027,1214 Z"/>')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='courtyard-over-tunnels':
        e['text']="The courtyard lies on floor-L1 over the tunnels, with a wall all the way round. The only way up is the flight of stairs from the north tunnel: it runs under the courtyard's north wall and comes out in the paved square. svgq reach calls the courtyard an island because that wall lies over the flight; people walk under it."
        e['applies_to']={"box":[1008,992,1104,1119]}
    if e['id']=='south-way-open':
        e['meant']=True
        e['text']="The way south of the courtyard is a part players cannot reach (F-03): the courtyard's south wall stands across it at full height, with only a shallow niche on the courtyard's side. So it is a floor of its own on floor-L1 with paler walls. It is left open at y 1214, where the data ends; the data lists no exit there, so nothing is drawn beyond and it has no name."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Looked again in 3D from both sides and from above: the wall stands across at full height, and I know of nothing that opens it. wall-tcdd6d is now closed all the way round and floor-5 ends at it. The way south is floor-9, with data-unreached on wall-7 and wall-8, still open at y 1214. wall-7 starts at 1027,1117 and its short piece is gone. The dashed tunnel lines are as before. The handoffs south-way-open and courtyard-over-tunnels have new words.","changed":["wall-tcdd6d","wall-7","wall-8","floor-5","floor-9"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# 190/2, round r0\n\nFirst drawing. There were no remarks and no findings.","# 190/2, round r1\n\nF001: fixed. The courtyard is closed to the south by its wall; I had taken the niche in it for an opening. The way south behind it is now a floor of its own with paler walls, as nobody can reach it.\n\nThe drawing as a whole:")
r=r.replace("- Where the courtyard's way south leads. It is left open where the data ends.","- What the way south of the courtyard is for. Players cannot reach it from the courtyard, and it is left open where the data ends.")
open('out/report.md','w').write(r)
