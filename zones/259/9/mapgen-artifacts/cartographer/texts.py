import json,re
NS=[(704,832),(832,960),(960,960),(1216,960),(1216,1088),(832,1216),(1088,1216),(1216,1216),(960,1344)]
EW=[(768,768),(1024,768),(1280,768),(896,1280),(1024,1280),(1280,1280)]
f=lambda L:', '.join(f'({x},{y})' for x,y in L)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='waterway-ground':
        a='The outer walls meet the side walls of the ways, so each area between them is closed and can be filled up to its lines.'
        assert a in e['text']
        e['text']=e['text'].replace(a,'The outer walls no longer meet the side walls of the ways between two basins: the waterway runs on from basin to basin there (see channel-strips). It is still closed all round by the outer walls and the ways, and can be filled up to those lines.')
i=[k for k,e in enumerate(h) if e['id']=='gate-necks'][0]
h[i]={"id":"channel-strips","for":["decorator","reviewer"],"applies_to":{"box":[640,704,1352,1416]},
"text":"New, for the remark channels-run-on-beside-the-ways and F001: the water now goes on through the strips on both sides of the way at all 15 crossings between two basins. Each strip is channel, not floor: 7 px wide, from the edge of the way (9 px from its middle) to the outer wall (16 px from its middle), and 16 px long, 8 px to each side of the middle. Water that ended at the old walls has to reach through them, so that the basins join. Middles, way from north to south: "+f(NS)+"; way from west to east: "+f(EW)+". The notch in the middle of each strip, 4 px deep, and the small pipe mouths on the outer walls stay out on purpose (W-07)."}
h.append({"id":"unseen-wall-at-crates","for":["reviewer"],"applies_to":{"box":[960,1097,980,1105]},
"text":"stops.geojson has one unseen wall, 12 px long at y 1101 in the hall in H-8. It lies on the north edge of the crates at the hall's west wall that the brief lists as not floor. It closes no way, so it has no line."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
new=open('out/drawing.svg').read(); old=open('drawing.svg').read()
g=lambda s:dict(re.findall(r'<path id="([^"]+)"[^>]* d="([^"]+)"',s))
o,n=g(old),g(new); ch=[k for k in n if o.get(k)!=n[k]]; assert len(ch)==33 and set(o)==set(n)
json.dump([{"id":"F001","reply":"fixed","text":"At (1024,768) the outer walls now turn at y 752 and y 784 and join across the gap, so a strip of waterway links the basins on both sides of the way. I measured the other 14 crossings in the texture: all have the same strip, 7 px deep and 16 px long on both sides, and all are drawn the same way. The one named at about (760,768) has its middle at (768,768). The 4 px notch in the middle stays out. The ways are unchanged. The handoff channel-strips tells the decorator to take the water through.","changed":ch}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace('There were no remarks and no findings for this round.','''This run is for a regeneration ticket: the map's feedback changed. The drawing is the last one, with one change.

## Remarks and findings
- **channels-run-on-beside-the-ways**: done at all 15 places. The outer walls end 16 px from the middle of the way, 7 px before its edge, and a short line joins them there, on both sides. The basins now join along the ways. The ways and the floor are unchanged.
- **F001**: fixed by the same change. In the texture all 15 crossings measure alike: 7 px deep, 16 px long, on both sides.
- The handoff `channel-strips` tells the decorator that the water goes on through the strips.''')
r=r.replace('## Drawn','## Drawn (from the last run, still so)')
r=r.replace(', the pipe mouths on the outer walls and the narrow strips beside the inner gates.',', the pipe mouths on the outer walls and the notch in the middle of each strip, 4 px deep.')
a=r.index('- The storage platforms are'); b=r.index('- The pillars are')
r=r[:a]+'- The storage platforms are 1.1 to 1.2 yalms high and have no line. W-05 now says that a platform up to about 1.5 yalms has one only where the game map draws it, and it does not. `measure.py drops` still lists them, with the edges of crates and racks on them.\n'+r[b:]
r+='''- `svgq.py doors` finds no line at the door _77b. That is the great gate of the passage to 259/11, which is open on purpose; the walls there did not change.
- The strips are 7 px wide between the middles of two 3 px lines, so about 4 px of water will show.
'''
open('out/report.md','w').write(r)
