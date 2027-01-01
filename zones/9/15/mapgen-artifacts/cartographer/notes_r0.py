import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='corridor-tone']
for e in h:
    if e['id']=='stair-corridor':
        e['applies_to']={'box':[691,851,902,1037]}
        e['text']=("The corridor that goes down from the hall's west door to -64 is not on the game's map. Its open end at (704, 960) is taken as the exit to Promyvion - Vahzl (22): "
          "the whole-zone view shows an open arch there, 8 yalms wide, and nothing of this zone beyond, because another zone begins. The brief's spot for the exit, (770, 1048), is set by hand and lies behind solid wall. "
          "The way past the exit (floor-16) runs north from y 960 to y 912 and fades out; it is drawn past the data on purpose (E-02, F005). Name and arrow belong at its north end, about (704, 912). "
          "The corridor lies 6 px beside the upper west corridor: two corridors with a wall each, not a doubled line.")
    if e['id']=='stairs-west':
        e['text']=("Stairs, drawn as plain floor: long flights in the upper west corridor (climbing south from -48, then east to -16) and in the stair corridor. "
          "The stair corridor is level at -48 to about (832, 960), then goes down south, west and north to -64 at its exit at (704, 960). See the trims for where the flights start and end.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F005","reply":"fixed","text":"A piece of floor in context (floor-16), x 691 to 717, now runs from y 960 north to y 912 and joins floor-1 without a seam. In the preview both side walls go on along it, solid, and all of it fades out by about y 920. floor-1, wall-t063f7 and wall-t09d01 are unchanged, and no line stands across. The whole-zone view shows an open arch at y 960. The handoff stair-corridor now names the exit and says where its name and arrow belong.","changed":["floor-16"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; r=open(p).read()
new='''# Notes, map 9/15

## Run of 2026-12-31, round 0
For the regeneration ticket about the exit to Promyvion - Vahzl. One finding, no remarks.
- F005, done: the stair corridor goes on past its exit at (704, 960), north to y 912, and fades out (floor-16). Nothing else in the drawing changed.
- The name and the arrow are the decorator's. The handoff says where they belong.
- Handoff: stair-corridor and stairs-west are brought up to date. corridor-tone is taken out, as the tone seam is gone (F002).
- This replaces two older points below: the fade that was tried and undone at this end, and the doubt about what lies past it.

Unsure:
- That this end is the exit is concluded from the open arch and from the brief, which has no other open end for it. The brief's own spot, (770, 1048), is set by hand and lies behind solid wall. Nobody has tried it in the game.
- `svgq.py finish` lists one gap, at (717, 960): two corridors 6 px apart, which is meant. It also lists seven drops of 1.2 to 2 yalms with no line, two on the pit floor and five at the ends of the hall's middle platform. They were not looked into in this round.
'''
open(p,'w').write(r.replace('# Notes, map 9/15\n',new,1))
