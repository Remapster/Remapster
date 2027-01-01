import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='broken-stairs-no-arrow']
h.append({"id":"broken-stairs-arrows-size","for":["reviewer"],"applies_to":{"box":[1334,824,1376,1160]},
"text":"broken-stairs-arrows: the two red arrows cross ledge-49 and ledge-50 at (1350, 832) and (1350, 1152), pointing west. They are 18 px long, the same size as those at the rubble. The stair is only 12 px wide from line to line, so less than 1 px of floor stays free on each side of the head, not the 2 px of E-09; the length in the remark went first. All five stair lines of each flight are there, moved by up to 4 px so that none lies under the ledge line, and three of them have a gap where the arrow runs."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a=s.index('One new remark'); b=s.index('## As before')
s=s[:a]+'''One new remark, no findings. New are the two arrows at the broken stairs, with the stair lines there moved to fit. Water, fountain, all other stairs, the three arrows at the rubble and the labels are as they were.

## Remarks

- **broken-stairs-arrows**: done. A small red one-way arrow crosses each of the two new ledge lines, at (1350, 832) in K-7 and (1350, 1152) in K-9, pointing west. Each is 18 px long, the same size as those at the rubble. The five stair lines of each flight stay, now at x 1336, 1340, 1344, 1354 and 1358: one had lain right beside the new ledge line. The three that the arrow would run into have a gap there. No name and no other sign.
- **rubble-arrows**: done in the last run, unchanged. The arrows cross at E-8 (672, 1083) pointing south, H-7 (979, 864) pointing east and H-6 (1043, 736) pointing east, each 18 px long.

'''+s[b:]
i=s.index('- The broken stairs in the two'); j=s.index('- The eighth basin')
s=s[:i]+'''- The arrows on the broken stairs are tight: the stair is 12 px wide from line to line, so less than 1 px of floor stays free on each side of the head, where the style guide (E-09) asks for about 2 px. At 16 px long a little over 1 px would stay free, but the arrows would be smaller than those at the rubble.
'''+s[j:]
open(p,'w').write(s)
