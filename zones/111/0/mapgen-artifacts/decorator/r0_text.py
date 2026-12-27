import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='psoxja-arrows':
        e['applies_to']['box']=[520,720,1380,1430]
        e['text']="Feedback psoxja-one-arrow: each of the six Pso'Xja exits has one straight arrow from its tower to its label and no leader. The arrows cross walls and terraces on purpose, and this goes before E-05, N-11 and the earlier finding F001. No head lies on a line. The tails start 18 px from the tower's middle, at the north, middle and south towers 21 px, to stay off the dashed covered way and the buttress. The east tower's label stands in the south-east: the nearer free ground north-east of the tower is too narrow to keep 3 px from the walls."
    if e['id']=='pits-as-ponds':
        e['text']+=" The regeneration ticket says to leave them as ponds until #350 is answered."
h.append({"id":"sea-name-place","for":["reviewer"],"applies_to":{"box":[1383,911,1907,1078]},"text":"The name Sea of Shumeyo stands at (1645, 992), as the regeneration ticket gives it. water-names.json suggests (1662, 1006); there the grid line at y 960 would run through the first line."})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
json.dump([
{"id":"F008","reply":"fixed","text":"The short arrow and the leader are gone. One straight arrow, as feedback psoxja-one-arrow asks, starts 21 px from the tower's middle, just past the covered way, so both dashed sides stay visible. Its head is on bare paper at about (955,816), under the label, which moved to (976,780). The arrow crosses the terraces on its way, which the remark allows.","changed":["exit.zone_line:z33g"]},
{"id":"F009","reply":"fixed","text":"The leader is gone. One arrow goes south from the tower to the label, now at (884,1402) in the free ground between the canyon and the south terrace. It crosses only the tower's own cliff, squarely, and no longer the road to Ranguemont Pass (F002).","changed":["exit.zone_line:z33e"]}],
open('out/replies.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report, decorator, 111/0, r0

Changed in this run, in labels.json only
- Regeneration ticket: the Sea of Shumeyo has the type sea, one word to a line, at (1645, 992). No grid line runs through its words.
- Feedback psoxja-one-arrow: each of the six Pso'Xja exits has one arrow from its tower to its label and no leader. The labels stand in free space: northwest tower to the west, north and middle towers to the north, southwest tower to the south, east and south towers to the south-east.

Findings
- F008: fixed. The covered way of the middle tower is clear; the arrow starts past it.
- F009: fixed. The leader is gone, and the arrow goes south.
- F001, kept only in part: the arrow of the middle tower starts at its tower, but is long again and crosses terraces. The feedback asks for this.
- F002, kept: the arrow of the southwest tower does not cross the road to Ranguemont Pass.
- F003, kept: the sea is unchanged and follows the coast.

As before
- The sea, the three pits drawn as ponds (the ticket says to leave them until #350 is answered), the towers with their stairs, and the four other exits.

Unsure
- The arrow of the east tower is about 250 px long and crosses three drawn lines. The free ground north-east of the tower is nearer, but too narrow for the label.
- The arrow of the middle tower crosses several terrace lines; no free space is nearer.
- Three arrows start 21 px from the tower's middle, not 18, to stay off the covered way or the buttress.
- water-names.json suggests (1662, 1006) for the sea's name; I took the ticket's position.
- Where the sea ends in the north and south is still my choice: no source shows a shore there.
""")
