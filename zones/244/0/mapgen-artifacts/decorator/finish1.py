import json
json.dump([{"id":"F009","reply":"fixed","text":"The gold of house-market now fills the court: its north, east and south edges lie on the street wall wall-t52260 (R-06), its front is on the same line as before, only longer. Corners (917,760), (962,734), (1001,803), (958,828), so 3 to 11 px further out than the corners you gave: the game map shows one single line on each of those three sides, and with your corners a sliver of floor about 5 px wide would have stayed between two lines. The strip that looked like a way round the shop is gone. Steps, leader and dot are unchanged.","changed":["house-market"]}],open('out/replies.json','w'),indent=2)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='market-on-wall']
h.append({"id":"market-on-wall","for":["reviewer","cartographer"],"applies_to":{"box":[915,732,1003,830]},"text":"house-market (F009) now covers the strip round shop 447 that nobody reaches, up to wall-t52260 on the north, east and south. The strip needs no closing in the drawing."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
s=open('out/report.md').read()
s=s.replace("# Upper Jeuno 244/0, decorator, round r0\n","""# Upper Jeuno 244/0, decorator, round r1

## Round r1
- F009: fixed. The gold of M & P's Market reaches the court wall on the north, east and south, as on the game map, and the strip of floor round it is gone. It lies on the wall, a few px further out than the finding's corners, so that no thin sliver is left between two lines.
- The cartographer closed the east alley with a wall between the two gold halls. The halls still fit it; nothing of mine had to change.

The rest is from round r0.
""").replace("Everything else is as in the last run.","Everything else is as in the run before.")
open('out/report.md','w').write(s)
