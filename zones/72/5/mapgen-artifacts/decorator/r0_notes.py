import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='whitegate-name': e['text']=e['text'].replace('New by N-02: the','By N-02 the')
h=[e for e in h if e['id'] not in('nyzul-isle-at-the-stair','staging-point-grid-line')]
h+=[{"id":"nyzul-isle-at-the-stair","for":["reviewer"],"applies_to":{"box":[1100,1000,1220,1080]},
"text":"The name Nyzul Isle north of the covered way follows the remark nyzul-isle-at-the-stair. On one line it is 123 px wide and would cross the walls at x 1100 and x 1219, so it has two lines. Its anchor is at y 1036 in place of about 1045, as the second line would otherwise touch the north wall of the way at y 1076. That the name stands three times on the map, with H-3 and the staging point, is what the remark asks."},
{"id":"staging-point-grid-line","for":["reviewer"],"applies_to":{"box":[1415,1045,1600,1120]},
"text":"The check svgq labels reports the grid line y 1088 through Nyzul Isle / Staging Point. The remark staging-point-name sets this place, so it stays."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator's report, 72/5, round r0

## Remarks

- **nyzul-isle-at-the-stair**: done, the one change of this round. "Nyzul Isle", type region, stands just north of the covered way, with no leader and no arrow. One line is 123 px wide and does not fit between the walls at x 1100 and x 1219, so it has two lines. Its anchor is at (1160, 1036), 9 px higher than the remark's "about 1045", to keep clear of the wall at y 1076.
- **staging-point-name**: was there already, kept as it is.
- **camp-gates**: were there already, kept as they are. Both doors of the camp have their two thin lines, and no other door has any.
- **platform-stencil**: was done already, kept.
- **no-drop-halls**: was done already. No red arrow is on the map.

There were no open findings.

## The regeneration ticket

The pale outer walls of the three low terraces are the cartographer's. They show pale in the preview. Nothing in the decor lies on the terraces, and no arrow came back.

## Kept

- `decor.svg` is unchanged: seven flights of stairs, six platforms, eight pillar bases, two gates.
- The names Nyzul Isle in H-3 and Aht Urhgan Whitegate.
- No water and no exits on this map.

## Checked

The preview of the whole map, and the map beside the game map, with the camp and the covered way close up. `decor-check` and `leaders` report nothing. `labels` reports one thing: the grid line y 1088 runs through "Nyzul Isle / Staging Point". The remark sets that place, so it stays.

## Unsure

- The size of the new name is that of the type region. I cannot see 79/2, so I did not compare it with Periqia there.
- The brief puts the Runic Portal at two spots set by hand, one on each side of the east platform. I take both for that platform.
- Nyzul Isle in H-3 stands under the title on the game map. If mapgen's title takes it in, that label would be there twice; the remarks say it stays.
''')
