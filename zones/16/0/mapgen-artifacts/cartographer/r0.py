import json
p='out/drawing.svg'; s=open(p).read()
def after(s,start,new):
    i=s.index(start); j=s.index('\n',i)+1
    return s[:j]+new+'\n'+s[j:]
L='<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'
s=after(s,'<path id="wall-9"',L%('wall-32','M670,797 L687,797'))
s=after(s,'<path id="wall-26"',L%('wall-33','M1219,1225 L1219,1238'))
open(p,'w').write(s)
h=json.load(open('out/handoff.json')); o=[]
for e in h:
    if e['id']=='gaps-plain':
        e={"for":["decorator","reviewer"],"id":"pits","text":"The seven closed openings inside the islands are pits, by remark openings-are-pits: wall-t1a862, wall-t9bc0a, wall-t69677, wall-t71e46, wall-t39acd, wall-t186fa, wall-ta2fe3. Their brown fill is meant. In the large one (wall-t186fa) the way at 1320,1280 and the round platform at 1377,1280 are floor and stay light. The emptiness outside the islands keeps the paper colour."}
    if e['id']=='ruins':
        e['applies_to']['box']=[660,790,890,900]
    if e['id'] in('ruins','ruins-south-east'):
        e['text']+=" Free-standing ruins of about 12 px and less stay out, except wall-33 near 1219,1231, drawn for finding F002."
    o.append(e)
json.dump(o,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F002","reply":"fixed","text":"Both are drawn as rm-s-wall_built: wall-32 from 670,797 to 687,797 and wall-33 from 1219,1225 to 1219,1238. The 3D view shows both as standing ruined walls. For wall-33 the height map has only a low footprint; the texture map, the barriers and the 3D view show the wall. About a dozen other free-standing ruins are 12 to 13 px long too, such as near 1258,1220 and 1546,1212. They stay out, as the finding allows.","changed":["wall-32","wall-33"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Report, map 16/0, round r0 of the regeneration

**Remark openings-are-pits: done**
- The seven closed lines have data-pit="1": wall-t1a862, wall-t9bc0a, wall-t69677, wall-t71e46, wall-t39acd, wall-t186fa, wall-ta2fe3. No line was moved.
- In the preview all seven are brown. The way at 1320,1280 and the round platform at its end stay light.
- The old handoff entry `gaps-plain`, which argued against the fill, is replaced by `pits`.

**Finding F002: fixed**
- Two ruined walls added: wall-32 (670,797 to 687,797) and wall-33 (1219,1225 to 1219,1238).

**Left as it was**
- Everything else in the drawing. Finding F001 is for compose.

**Unsure**
- About a dozen other free-standing ruins are 12 to 13 px long, as long as wall-33, and are not drawn. If equal length is to decide, either they come in or wall-33 goes.
- The game map shows no ruins at all.
- The game map could not be lined up exactly with the data; positions follow the data.
''')
