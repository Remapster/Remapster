import json
R="1056,1180 1060,1181 1062,1185 1061,1190 1057,1192 1052,1191 1050,1187 1051,1182".split()
d='M'+' L'.join(R)+' Z'
f='out/drawing.svg'; t=open(f).read()
a='L1047,1207 L1029,1189 Z"/>\n<path id="wall-td6e91"'
assert t.count(a)==1 and 'wall-13"' not in t
t=t.replace(a,a.replace(' Z"/>',f' Z {d}"/>',1))
b='<path id="wall-8" class="rm-s-wall_built" data-layer="walls" d="M919,1335 L922,1335"/>\n'
assert t.count(b)==1
t=t.replace(b,b+f'<path id="wall-13" class="rm-s-wall" data-layer="walls" d="{d}"/>\n')
open(f,'w').write(t)
f='out/handoff.json'; h=json.load(open(f))
for e in h:
    if e['id']=='root':
        e['applies_to']['box']=[1042,1172,1070,1200]
        e['text']="The great root is a solid thing people walk round: the closed natural line wall-13, about 12 px across, with bare paper inside, as the remark root-outline asks. It is no hole and no pit, so it has no mark. The game map shows nothing here. The line is the whole drawing of the root: the older landmark shape for it (F005) is no longer needed on top. By the remark, all six chambers with this root in the zone get the same outline."
json.dump(h,open(f,'w'),indent=1,ensure_ascii=False)
