import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='floor-corner-at-passage']
h.append({"id":"inlet-water","for":["reviewer"],"text":"The water of the south pool now fills the new inlet beside the landing of the south wreck, up to the bank the cartographer drew for remark landing-hollow. The loose planks floating in it are left out, as elsewhere.","applies_to":{"box":[960,1215,1000,1250]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, map 54/11, regeneration run, round r0

## Remarks

- **neck-step-arrows**: kept from the last run. A small red one-way arrow crosses each ledge: J-5 at (1286,702), pointing west, and J-9 at (1217,1091), turned by 70 degrees. The size is K 0.3 and not about 0.4, because at 0.4 both heads lay on the shore line across the neck.
- **no-drop-banks**: kept. No arrow stands in F-7 or H-10, and both ledge lines run without a gap.

## Changed

- The floorplan has a new inlet beside the landing of the south wreck (H-10). The water stopped halfway into it; it now fills it up to the new bank.

The new pale caves of the neighbouring maps have no name, arrow or other decor, as their remark asks. The rest of the decor and the label are as they were. There were no open findings.

## Unsure

- The arrow in J-5: the tip of its head and its light border still lie on the shore line. About 4 px farther south it would be clearer, but the remark names the position, so it stays there.
- The sea's edge northwest of the north reef: neither the data nor the game map shows where it runs.
- The four caves with ledges 12 to 15: taken as ramps people walk both ways, read from the height map only, not tried in the game.
- The pillars in the pools and the shrine are not on the game map. They can go if the map should stay closer to it.
''')
for e in h:
    if e['id']=='neck-arrows':
        e['text']=e['text'].replace('the light border of the head still touches that line','the tip of the head and its light border still lie on that line')
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
