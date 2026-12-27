import json,re
ids=re.findall(r'<path[^>]*id="(ledge[^"]*)"[^>]*\bd="([^"]*)"',open('maps/4/drawing.svg').read())
inner=[i for i,d in ids if i!='ledge-1'];d=dict(ids)[inner[0]]
n=[int(float(v)) for v in re.findall(r'-?\d+(?:\.\d+)?',d)];box=[min(n[::2])-2,min(n[1::2])-2,max(n[::2])+2,max(n[1::2])+2];assert len(inner)==1
W={'F001':'All three drops have a ledge from wall to wall, at the same sills as on 68/2 and 68/3.',
'F002':'Each of the three new ledges has a red arrow from the higher floor down to the lower, like those on 68/2 and 68/3. They are 10 % smaller, which does not show from map to map.',
'F003':'A ledge closes the neck between the large hall and the round hall from wall to wall.',
'F004':'The red arrow crosses the new ledge from the large hall down into the round one, with its head on open floor.',
'F005':'All six pillars stand as small closed outlines, like those on 68/5 and 68/7.',
'F006':'All ten pillars stand as small closed outlines, like those on 68/5 and 68/7; the red arrow at the round hall keeps clear of them.',
'F007':'All five pillars stand as small closed outlines, like those on 68/5 and 68/7.',
'F008':'One line runs along the foot of the bank and ends open where the ground rises gently.',
'F009':'Both banks have one line along the foot, open where the ground rises gently.',
'F010':'Both banks beside the shrine have one line along the foot, open where the ground rises gently.',
'F011':'One line runs along the foot of the bank, from the cave wall to its gentle side.',
'F012':'Both banks have one line along the foot, open where the ground rises gently.',
'F013':'The edge toward the floor is now the thin water edge, as on 68/2 and 68/6.',
'F014':'The edge toward the floor is now the thin water edge, as on 68/2 and 68/6.',
'F015':'The five pillars are round, with a thin line and an open middle, as on 68/5 and 68/7.',
'F016':'The arrow has the full size of those on 68/2 and 68/3. Its wings lie over the walls of the narrow way, as on those maps.'}
s='All 16 findings are fixed. The seven maps now draw the one-way drops, pillars, raised banks, ponds and red arrows alike, and all eleven passages are still open and in line on both maps. One small difference is left: 68/4 draws a second line on its raised bank, where the other maps draw one.'
new=[dict(map='68/4',role='cartographer',cell='H-8',box=box,ids=inner,severity='low',category='design',title='The raised bank has a second line, the other maps draw one',
 text=f'{inner[0]} draws the upper step of the raised bank, inside ledge-1. The same banks on 68/1, 68/2, 68/3, 68/5 and 68/7 have that upper step too, and there only the outer foot has a line, as a second one so close would crowd the corner (Z-01). Right: take out {inner[0]} and keep ledge-1.')]
json.dump({"format":"remapster-review-delta/1","summary":s,"new":new,"changes":[{"id":k,"status":"fixed","why":v} for k,v in W.items()]},open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('# Zone review r1, zone 68\n\n'+s+f'''

## What I am unsure of

- **Upper step of the raised banks**: it rises 1.5 to 2 yalms, so by W-05 alone it could have a line on every map. The cartographers of five maps left it out so as not to crowd the corner; I followed them and raised {inner[0]} on 68/4, as low. An editor may want it the other way round.
- **Small shelves in cave corners**, such as at 68/2 (1320, 985) and (920, 1062), rise about 1 to 2 yalms against the wall and have no line. 68/3 and 68/7 have short ledges at some corners, but those stand in a way people walk and are up to 3.5 yalms high. I took the shelves for nooks that may be left out (W-07) and raised nothing.
- **Red arrows in narrow ways**: on 68/2, 68/3 and 68/6 the heads lie over the walls, and their light border pales the lines. The reviewers of 68/1 and 68/7 have raised the border for compose, so I did not raise it again.
- **Arrows at a passage**: where the drop lies just past a passage, only the map with the drop has the arrow. The style guide asks for no more.
''')
print(box,inner,len(W))
