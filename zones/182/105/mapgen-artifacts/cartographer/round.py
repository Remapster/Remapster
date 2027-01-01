import re,json
s=open('out/drawing.svg').read()
NW={3:9,4:8} # first points that lie on the wall line: kept as they are
for i in (2,3,4):
    d=re.search(rf'id="floor-{i}"[^>]*? d="([^"]+)"',s)[1]
    p=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)]
    mid=lambda a,b:(round((a[0]+b[0])/2),round((a[1]+b[1])/2)); f=lambda a:f'{a[0]},{a[1]}'
    k=NW.get(i)
    if k is None:
        o='M'+f(mid(p[-1],p[0]))+''.join(f' Q{f(a)} {f(mid(a,p[(j+1)%len(p)]))}' for j,a in enumerate(p))+' Z'
    else:
        o='M'+' L'.join(map(f,p[:k])); r=p[k:]
        for j,a in enumerate(r): o+=f' Q{f(a)} {f(mid(a,r[j+1]) if j+1<len(r) else p[0])}'
        o+=' Z'
    assert s.count(d)==2; s=s.replace(d,o)
open('out/drawing.svg','w').write(s)

h=json.load(open('out/handoff.json'))
e=next(x for x in h if x['id']=='sand')
e['text']=("Sand with bushes lies on the paving. The three large patches are natural floor, cut out of floor-1, with an uneven edge and no wall line on the paving side: floor-2 near (620,770), floor-3 near (835,750), floor-4 near (625,1262). They are ground people walk on, no holes. The colour of floor-2 is close to the land outside, so its trees and bushes matter: they show that it is ground. In the texture they stand near (611,741), (601,758), (614,766) and (598,775). "
"The smaller patches near (660,640), (1200,1094) and (1175,1150) and the strips at the breaks stay laid floor on purpose.")
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"The three large sand patches are now rm-f-floor_field pieces cut out of floor-1, with an uneven edge after the texture and no new wall line: floor-2 near (620,770), floor-3 near (835,750), floor-4 near (625,1262). In the composed preview they read as ground to me: every real edge of the platforms has a dark line, and these have none. floor-2 is the weakest, as its colour is close to the land outside and my preview has no bushes; please look at it with the decor on. The small patches and strips stay as they were.","changed":["floor-1","floor-2","floor-3","floor-4"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('''# Report of the cartographer, map 182/105, round r0

There were no remarks, no findings and no game map.''','''# Report of the cartographer, map 182/105, round r0 of the regeneration ticket

## Remark ticket-2026-12-31 and finding F001: done
- Checked first: the texture shows sand at all three places. They are now natural floor, cut out of the laid floor, with an uneven edge and no new wall line: `floor-2` near (620,770), `floor-3` near (835,750), `floor-4` near (625,1262).
- In the composed preview they read as ground, not as holes, so they stay. `floor-2` is the weakest: it lies free in the paving and its colour is close to the land outside. The preview has no trees or bushes, which will help it.
- The sister arenas 182/103 and 182/110 are not in my folder, so I could not compare with them.
- No wall was changed.

There is no game map.''')
r=r.replace('- All floor as laid stone.','- The floor as laid stone, but for the three large patches of sand.')
r=r.replace('- The patches of sand. As natural floor they had the colour of the land outside and looked like holes in the platforms.','- The smaller patches of sand, near (660,640), (1200,1094) and (1175,1150), and the strips at the breaks: they stay laid floor, as F001 allows.')
r=r.replace("- Whether the sand should show in some other way, for instance by the decorator's bushes.","- Whether `floor-2` still reads as ground to others once the decor is on.\n- The east edge of `floor-4`, between y 1255 and 1290: a floating rock hides part of it in the full picture, so it may be a few px off.")
open('out/report.md','w').write(r)
