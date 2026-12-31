import json
p='out/decor.svg';s=open(p).read()
old='x="686.40" y="789.60" width="44.8" height="16.0" transform="rotate(-90 704 798)"'
assert old in s
s=s.replace(old,'x="685.4" y="788.1" width="44.8" height="16" transform="rotate(-90 703 796.5)"')
open(p,'w').write(s)
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id'] not in('bank-arrow','house-fronts-doubled')]
h+=[{"id":"bank-arrow","for":["reviewer"],"applies_to":{"box":[1322,1100,1366,1148]},"text":"The arrow at the bank follows remark arrow-starts-above: turned to the south-west, square across the ledge, in the same size (0.55). The chamber is only a little longer than the arrow, so its anchor is at (1346.4,1121.6), which leaves about 2 px free at the tail and at the tip. That people cannot climb back is measured from the heights, not tried in the game."},
{"id":"arrow-to-map-1","for":["reviewer"],"meant":True,"applies_to":{"box":[688,780,720,824]},"text":"The small arrow at the end of the two north-west tunnels follows remark arrow-to-map-1. There is no ledge here on purpose: the drop and its ledge are on 65/1. Its anchor is at (703,796.5), about 1 px left of and above the place in the remark, so that its head keeps clear of the fading wall of the tunnel from the east."}]
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Mamook, map 65/3, round r0

A run for a regeneration ticket. Two remarks, both done; no open findings. The rest of the decor is unchanged.

- arrow-starts-above, done: the arrow at K-9 points south-west, square across the ledge, in the size it had. Its tail is on the high floor, its whole head on the low floor.
- arrow-to-map-1, done: a small arrow (size 0.4) points up where the two north-west tunnels meet. It is about 1 px left of and above the place named, so that its head does not touch the fading wall.
- The four short front walls of the houses are gone from the drawing. Each house now has one even outline, and no floor shows between it and the court.

## Unsure
- At K-9 only about 2 px stay free at each end of the arrow. A smaller one would have more room, but the remark keeps the size.
- Both drops are measured from the heights, not tried in the game.
- In 3D the stream beds look like mud, and the game map shows no water. They are drawn to match 65/1.
''')
