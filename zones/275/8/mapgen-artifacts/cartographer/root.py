import json
p='out/drawing.svg'; s=open(p).read()
ring='M864,1024 L868,1025 L870,1029 L869,1034 L865,1036 L860,1035 L858,1031 L859,1026 Z'
old='<path id="floor-10" class="rm-f-floor_built" data-layer="floor-L0" d="M855,997 L873,997 L891,1015 L891,1033 L873,1051 L855,1051 L837,1033 L837,1015 Z"/>'
assert s.count(old)==1
new=old.replace('data-layer="floor-L0" d','data-layer="floor-L0" fill-rule="evenodd" d').replace('Z"/>','Z '+ring+'"/>')
new+='\n<path id="wall-root" class="rm-s-wall" data-layer="walls" d="'+ring+'"/>'
open(p,'w').write(s.replace(old,new))
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='roots':
        e['applies_to']={'box':[850,1016,878,1044]}
        e['text']="The great root is a solid thing that people walk round, drawn by the remark root-outline: one closed natural outline (wall-root), about 12 px across, with bare paper inside. It is no hole and no pit, so it has no mark and no fill. The floor goes on all round it. It needs no landmark or stencil on top. The game map draws none; five other maps of the zone have the same root."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
