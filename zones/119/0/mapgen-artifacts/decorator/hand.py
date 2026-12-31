import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='road-width':
        e['text']=e['text'].replace('(ledge-30 to ledge-51) lie on its edges','(ledge-30 to ledge-51) lie on its edges, and the edges of the rock bridges (ledge-52 to ledge-65) on its ends')
d.append({"id":"road-stops-at-bridges","for":["reviewer"],"meant":True,"applies_to":{"feature":"road"},"text":"The road is one path in seven pieces. It stops at both edges of the four rock bridges, at the x given in the remark road-under-rock-bridges, as it runs under them. The gaps are meant."})
d.append({"id":"maw-name","for":["reviewer"],"applies_to":{"box":[1370,785,1692,820]},"text":"New label teleport.maw, Meriphataud Mountains [S], beside the Cavernous Maw at (1377, 801), as N-02 asks since 2026-12-30. The game map prints no name there. The place is the marker of the brief, which is set by hand and not exact."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator report, 119/0 Meriphataud Mountains, r0 of the regeneration

## Remarks
- **road-under-rock-bridges**: done. The light band of the road stops at both edges of the four rock bridges, at the x given: E-6 681 to 689, G-5 842 to 849, I-7 1194 to 1201, E-10 649 to 656. The plain floor of each bridge lies between the ends. The rest of the road is unchanged.
- **crystal-ridges-as-chains**: done in the last run and kept. Both ridges are chains through the points given.

## Added
- The name Meriphataud Mountains [S], small and pale, beside the Cavernous Maw in K-6 (N-02, a rule of 2026-12-30). The game map prints none.

## Kept from the last run
- Peaks, outpost, chains and the other seven labels.
- The road is drawn a little wider than in the data so that it can be seen. Its edges lie on the bank ledges, so decor-check names them.
- No water and no stairs: none found.
- The three castle towers are left out, as on the game map.

## Checked
- The four bridges at zoom 8, and the whole map in the preview beside the game map. All 8 labels are clear.

## Unsure
- The place of the Cavernous Maw is set by hand in the data and not exact; its name stands by that point.
- The remark crystal-ridges-as-chains speaks of a leader on Drogaroga's Spine, but there was none in the files or on the game map. None was added.
- The Outpost leader crosses the road as well as the street wall, one line more than the rule allows. The game map's leader does the same, so it was left.
- At the east end the Spine's given line runs up to about 4 px north of the middle of the ridge in the texture. The points were kept as given.
""")
