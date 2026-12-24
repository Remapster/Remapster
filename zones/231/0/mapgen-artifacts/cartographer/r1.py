import json
json.dump([
{"id":"F025","reply":"fixed","text":"A piece of floor on context now runs 32 px on past y 724 (to y 692), as wide as the gate (1203 to 1229). In the preview compose draws its thin sides and fades it like the other exits.","changed":["floor-60"]},
{"id":"F026","reply":"fixed","text":"The lowest height is set to -30, so one step of tone is 7.5 yalms, and the yards at -12 come out one shade darker than the walks. The square at Ranperre Gate (-8) turns a little darker too and still reads as lawn. Known side effects: the tone changes in a straight line at its stairs (x 576), two small light patches stand at its pillars (565,990 and 525,1040), and the plinths of the four small gold buildings show as light patches in the yards until the decorator's gold covers them.","changed":[]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e["id"]=="chateau-end": e["text"]="The drawbridge runs on past its north end (y 724) in a short faint piece, 1203-1229,692-724: the way to the Chateau d'Oraguille, where the data ends. It is no exit in the brief, but the game map names it."; e["applies_to"]["box"]=[1190,690,1242,800]
    if e["id"]=="chimney-plinths": e["text"]+=" Since the lowest height is set to -30, their plinths show as lighter patches in the darker yards: the gold should cover them as far as it can."
json.dump(h,open('out/handoff.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace("# Report: map 231/0, Northern San d'Oria, r0\n","""# Report: map 231/0, Northern San d'Oria, r1

## Round r1
- F025: the way to the Chateau runs on 32 px past the gate and fades out (floor-60).
- F026: the lowest height is set to -30. The yards of Laborman's Way are one shade darker than the walks, and so is the square at Ranperre Gate, which still looks right.
- Not sure: with this tone two small light patches show at the pillars of Ranperre Gate, and lighter ones at the four chimney plinths in the yards. The gold buildings should cover most of the latter.
- Nothing else in the drawing changed.

## Round r0
""")
open('out/report.md','w').write(s)
