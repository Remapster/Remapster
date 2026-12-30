import json
p='out/handoff.json'; H=json.load(open(p))
for h in H:
    if h['id']=='ledges-round-gorges':
        for a,b in [('(493,771)','(498,770)'),('(1246,787)','(1245,789)'),('(1043,1213)','(1038,1214)')]:
            assert a in h['text']; h['text']=h['text'].replace(a,b)
        h['text']+=" The gaps at D-6, J-6 and H-9 were set anew to the slopes of the height map in round r1 (F007, F008). They are narrow, about 8 to 10 px: keep them clear of names, trees and arrows."
json.dump(H,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F007","reply":"partly","changed":["ledge-tbbfd1","ledge-ta23ac"],"text":"D-6: done. ledge-ta23ac runs on along the face to (495,771), one px past the point asked for, as the face is still about 60 degrees there. The way through stays open up to (502,769). H-9: the ledge is carried on, but to (1042,1213), not to (1046,1218). In the height map the main face, 3.5 to 4.5 yalms high and 60 to 77 degrees steep, turns west at (1048,1213) and runs along y 1213. What goes down to (1046,1218) is only the lowest step under it, about 1.5 yalms high, so it has no line of its own. The face goes on at 60 to 70 degrees to about x 1039; the smooth slope, under 40 degrees, lies at about x 1035 to 1036. I stopped at x 1042, so that the gap to (1034,1215) can still be seen."},
{"id":"F008","reply":"fixed","changed":["ledge-tc8264"],"text":"ledge-tc8264 now starts at (1244,794), so the gap is about 10 px wide. That is one px further than asked, to lie more than 6 px from the dashed side of the tunnel, so that the end can taper. ledge-tae128 still ends at (1245,784), as the face there reaches to about y 786. Its end lies over the tunnel, 4 px from the dashed side, so it stays blunt."}
],open('out/replies.json','w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("# La Theine Plateau, map 102/0, round r0\n","""# La Theine Plateau, map 102/0, round r1

## Round r1: the two findings

- **F007**: partly. At D-6 `ledge-ta23ac` runs on to (495,771). At H-9 `ledge-tbbfd1` runs on to (1042,1213) and not to (1046,1218): the main rock face turns west there, and only a step of about 1.5 yalms goes down beside the cave mouth.
- **F008**: fixed. `ledge-tc8264` starts at (1244,794), so the way through at J-6 is about 10 px wide.
- Unsure: at H-9 the steep face goes on about 3 px past the end of the line, to about x 1039. The smooth slope is only 1 to 2 px wide. I kept the gap wider than that, so that it can be seen.

The rest of this report is from round r0.
""",1); open(p,'w').write(s)
