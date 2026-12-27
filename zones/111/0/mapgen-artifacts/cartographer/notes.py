import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='feiyin-unreached':
        e['text']="The ground beside and behind the gate of Fei'Yin is out of reach and has lighter lines. The data has no ground in the block round the corridor, x 1216 to 1280 and y 512 to 576; it is filled, because the game map shows one plain area. The ground reaches both sides of the corridor, x 1240 and 1257, and the end of the way at y 532; only the way itself is pale. In the preview the way is evenly pale past the exit and stops with a straight edge at y 532, without side lines: compose draws that part. The gate itself is one straight built wall at y 586, and the two small shapes south of it are its great legs. Smaller pillars and bones are left out."
    if e['id']=='three-pits-holes':
        e['text']+=" They have no data-hole or data-pit mark on purpose: the regeneration ticket says to leave them drawn as ponds until #350 is answered."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F010","reply":"fixed","text":"The ground of floor-9 now reaches both sides of the corridor, x 1240 and 1257, and the end of the way at y 532, so only the way itself is pale. The way past the exit, floor-8, keeps its place and its open end. One thing stays: in the preview that end is a straight pale edge at y 532 and does not fade softly. I tried the ground running on under the way, which kept the edge and made the corridor walls taper, and data-covered=\"yes\", which changed nothing; both are taken back. The rest of it is up to compose.","changed":["floor-9"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
i=r.index('## Drawn')
r="""# Beaucedine Glacier, map 111/0: report of the cartographer, r0

## This round

- F010, fixed: the ground behind the gate of Fei'Yin now reaches both sides of the corridor and the end of the way. The pale box is gone; only the way itself is pale. Nothing else in the drawing changed.
- The regeneration ticket's label for the Sea of Shumeyo is the decorator's. The three pits stay as they are, without a mark for a hole or pit, as the ticket asks.

The rest of this report describes the drawing as the last run left it.

"""+r[i:]
a=r.index("- The block round the corridor"); b=r.index("- The canyon to Xarcabard")
r=r[:a]+"""- The block round the corridor of Fei'Yin is filled as ground, though the data has none there.
- The way to Fei'Yin ends in the preview with a straight pale edge at y 532 and no side lines, where E-02 asks for a fade. Two changes in the drawing did not help; it looks like a matter for compose.
"""+r[b:]
r=r[:r.index("- The zone's name")]
open('out/report.md','w').write(r)
