import re,json
p='out/drawing.svg';s=open(p).read()
s,n=re.subn(r'<path id="floor-1[89]"[^\n]*data-layer="context"[^\n]*\n','',s);assert n==2
g='''<g id="lift-shaft" data-name="Lift shaft">
<path id="wall-4" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="M757,725 L907,725 L907,875 L757,875 Z"/>
</g>
'''
s=s.replace('<g id="passages"',g+'<g id="passages"');assert 'wall-4"' in s
open(p,'w').write(s)
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='doorways':
        a,b=e['text'].split(' The two passages to map 0');e['text']=a
    if e['id']=='ramp-edges':
        e['text']+=" The south end of each strip is open to the top of the ramp, so the ramp leads back up in the same hall: by E-09 these ledges get no red arrow."
h.append({"id":"lift-shaft","for":["decorator","reviewer"],"applies_to":{"box":[747,715,917,885]},"text":"The brown square is the open lift shaft in the middle of the building, a pit nobody can walk on (remark lift-shaft-pit, W-12). The corridors at (832, 875) and (907, 800) end at its sill, a wall line, and are no passages, though the brief lists them as ways to map 0. No lift, platform, name or arrow there."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
