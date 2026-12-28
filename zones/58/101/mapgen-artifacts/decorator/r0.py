import re,json
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'<path id="stair\.west\.\d+"[^>]*/>\n','',s); assert n==11
s,n=re.subn(r'<path id="stair\.west-foot\.7"[^>]*/>\n','',s); assert n==1
L=lambda i,d:f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>\n'
new=''.join(L(f'stair.west.{i+1}',f'M{x},{1558 if x<974 else 1563} L{x},1628') for i,x in enumerate(range(938,979,5)))
new+=''.join(L(f'stair.wide.{i+1}',f'M977,{y} L1073,{y}') for i,y in enumerate(range(1560,1529,-6)))
k=s.index('<path id="stair.west-foot.6"'); k=s.index('\n',k)+1
open(p,'w').write(s[:k]+new+s[k:])
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='differs-from-original':
        e['text']="The aft decor differs from the original 220/101 on purpose (remark west-flight and the settled F004 to F007): no stairs in the east, no ropes, one L-shaped shop counter in place of two, and three flights in the west: the steps up from the Lower Deck, the flight east between the two landings, and the first treads of the wide stairs going up north. The wide treads lie on the fading floor-3 and stop at y 1530; that is meant. Whether 220/101 needs any of this I cannot see from here."
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, 58/101, round r0

Only the stairs to the Main Deck changed.

- **west-flight**: all three flights are drawn now, and nothing leads east.
  - The first treads of the wide stairs are new: 6 lines, x 977 to 1073, y 1560 to 1530.
  - The flight between the landings moved east, to x 938 to 978. It was drawn at x 923 to 973, partly over the lower landing.
  - The steps up from the Lower Deck keep their place, y 1536 to 1566. The line at y 1572 is gone, as it lay on the landing.
- **no-sea**: followed; there is no water, and the paper outside the ship is plain.
- **Labels**: none, as before. The map has no exits and no game map, and the brief gives no names of places.
- The change of the map's title on master is not in my files.

The flights were measured in the 3D view from above and compared with the texture and height maps.

## Unsure

- The lines are 5 to 6 px apart (F-08), so each flight has more lines than the ship has steps.
- The wide treads lie where the floor fades out, so the last ones stand on almost plain paper.
""")
