import json,re
p='out/drawing.svg'; s=open(p).read()
for i in ('wall-8','wall-9'):
    a=f'<path id="{i}" class="rm-s-wall" data-layer="walls" data-pit="1" '
    assert s.count(a)==1
    s=s.replace(a,a.replace('data-pit="1" ',''))
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='lava-lake-rule']
for k,e in enumerate(h):
    if e['id']=='lava-pits':
        e['text']='The small lava pools, wall-14 to wall-32 without wall-30, are closed pit lines and compose fills them brown. Nothing of the decorator\'s belongs on them: no gold, no fill, no edge.'
        h.insert(k+1,{"id":"lava-lakes","for":["decorator","reviewer"],"applies_to":{"box":[708,1272,958,1469]},
         "text":"By the remark lava-lakes the two lakes of lava, wall-8 and wall-9, are no pits (W-12): closed wall lines without a mark, no floor inside and no fill, so they show the ochre of the land (M-04). That is meant, though the small pools beside them stay brown. Add no gold, no fill and no edge. The hall of 62/2 changes with them (Z-01)."})
        break
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
