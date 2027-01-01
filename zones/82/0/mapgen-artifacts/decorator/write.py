import json
W=lambda p,d:open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
six=['gate-g6-2a0','gate-k6-2a1','gate-l5-2a2','gate-k9-2a4','gate-g11-2a5','gate-j12-2a6']
W('out/replies.json',[
 {"id":"F008","reply":"fixed","text":"The gate _2a3 has two rm-f-ink lines, 1.5 px thick and 2.5 px apart, from the end of wall-50 to the end of wall-51, parallel to the slanted gate and halfway along the blocks. The space between them is filled with rm-f-gate_locked up to the inner edges of the blocks. Walls and floor are untouched. That it needs the Sliced Pole rests on the regeneration ticket; no file here says so.","changed":["gate-h7-2a3-locked","gate-h7-2a3-a","gate-h7-2a3-b"]},
 {"id":"F009","reply":"fixed","text":"Each of the six gates has two rm-f-ink lines, 1.5 px thick and 2.5 px apart, from block to block, halfway along the blocks, with nothing between them. In the 3D views all six stand shut. No file here says that one needs a key or an item, so they stay plain. tree-40 is clear of the gate at G-11.","changed":[i+s for i in six for s in('-a','-b')]}])
h=json.load(open('out/handoff.json'))
h.append({"id":"shut-gates","for":["reviewer"],"applies_to":{"box":[1064,872,1092,912]},"text":"The seven shut gates _2a0 to _2a6 are drawn by R-03, ids gate-*. Only _2a3 (H-7) is golden yellow between the lines, as the regeneration ticket says it asks for the key item Sliced Pole. On the finished map that yellow is #b28b40 and not #d8971a, because compose tones all colours down for a [S] zone. There is no red key (E-14) at H-7: no remark asks for one."})
W('out/handoff.json',h)
open('out/report.md','w').write('''# Decorator, map 82/0, round r0

For the regeneration ticket about the seven shut gates (R-03). Two findings were open, no remark was new.

- F008: done. The locked gate at H-7 (_2a3) has two thin lines from block to block, golden yellow between them.
- F009: done. The other six gates (G-6, K-6, L-5, K-9, G-11, J-12) have two thin lines each, plain between them. All seven stand shut in the 3D views.
- palisade-one-way-arrows, gone-logs, stone-crossings-one-way, batallia-line-break, tree-off-the-gate: done in earlier runs, unchanged.

Nothing else changed. The check of the decor still names the road at wall-61 (J-8), which is meant.

Unsure of:
- Which gates need something: only the ticket says that _2a3 asks for the Sliced Pole, and no file here tells about the other six. If one of them needs a key or an item, it wants the yellow too.
- The yellow at H-7 is duller on the finished map than in the style guide, as compose tones the colours down for a [S] zone. It can still be told from the plain gates.
- Abyssea - Vunkerl (J-8) and Spore Hollow stay out, as in the last run. Both are judgements: the first rests on the lists of exits and markers, the second on where the closed land lies.
- J-10: the gap between the two ends of the river is only about 6 px wide, so the red arrow touches the shore lines.
''')
