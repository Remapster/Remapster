import re,json
# id: area, x, y, sign (+1: 4 px up / 3 down, -1: mirrored), after the traced bounds
C={'wall-tb6b48':('north-hall',936,790,1),'wall-tb6ae9':('north-hall',984,790,1),'wall-t0f373':('north-hall',936,810,-1),'wall-t12004':('north-hall',984,810,-1),
'wall-t8ec34':('south-hall',936,1366,1),'wall-tdc3ed':('south-hall',984,1366,1),'wall-t96c70':('south-hall',936,1386,-1),'wall-t1bbc3':('south-hall',984,1386,-1),
'wall-t2cdf7':('ruins',960,896,1)}
s=open('out/drawing.svg').read(); holes=''
for i,(a,x,y,k) in C.items():
    assert i not in s
    d='M'+' L'.join(f'{x+p},{y+k*q}' for p,q in [(0,-4),(3,-2),(3,1),(0,3),(-3,1),(-3,-2)])+' Z'; holes+=' '+d
    g=s.index(f'<g id="{a}"'); e=s.index('</g>',g)
    s=s[:e]+f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n'+s[e:]
s,n=re.subn(r'(<path id="floor-1"[^>]*? d="[^"]*)"',lambda m:m[1]+holes+'"',s); assert n==1
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='platforms': e['text']='Low platforms with teal discs, 0.5 to 1 yalm high, at (832, 1088), (896, 1024), (896, 1152), (1024, 1024), (1024, 1152) and (1348, 1088), have no line. Nor have the thinner columns in the chambers, also those at (960, 882), (960, 911) and (960, 1280), and the pillars along the corridors. svgq drops lists the feet of many of them.'
    if e['id']=='hall-ledges': e['text']+=' An editor tried it in the game (F001, F002): nobody can drop here, unseen walls stop people at the edge of all three halls. So no red arrow belongs on them.'
h.append({'id':'upper-columns','for':['decorator','reviewer'],'text':'Nine more small closed outlines are thick columns that people walk round (remark upper-floor-columns, F005), not holes: (936, 790), (984, 790), (936, 810) and (984, 810) in the north hall, (936, 1366), (984, 1366), (936, 1386) and (984, 1386) in the south hall, and (960, 896). The last stands alone on purpose: the 3D view shows a thick column there, while the other columns of that chamber, and the one in the same place of its twin at (960, 1280), are thinner. Keep labels and symbols clear of them.'})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{'id':'F005','reply':'fixed','text':'All nine columns are drawn as small closed built outlines, the size of those beside the balconies, and taken out of the floor, with no hole mark. They stand on their traced places. The arrows one-way-north and one-way-south need no room any more, as the editors took them out (F002). The column at (960, 896) is thicker than the others in its chamber and than the one in the same place of the twin chamber at (960, 1280), by the 3D view, so those stay undrawn.','changed':list(C)+['floor-1']}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Report, 72/5, regeneration run, round r0

## This round
- Remark upper-floor-columns and F005, done: the nine thick columns of the upper floor are drawn as small closed outlines, the size of those beside the balconies, with the floor taken out and no hole mark. Four stand in the north hall, four in the south hall, one in the chamber at (960, 896).
- The 3D view confirms them. The one at (960, 896) is thicker than the other columns of its chamber. The twin chamber at (960, 1280) has only a thinner one in that place, so nothing is drawn there.
- Nothing else in the drawing changed. The handoff now says that nobody can drop from the hall ledges (F001, F002), so they get no red arrow.
- `walls.svg` was not in the sandbox. The ids and places of the nine traced lines come from the list the last run kept (`mapgen-artifacts/diff.txt`), so their shapes are drawn new inside those bounds and not copied.

## Drawn (from the last run, still holds)
- 17 chambers, their corridors and the three halls: one floor on level 0, straight built walls. All of it is laid stone.
- The sizes come from the traced lines and the height map. The pieces repeat on a 64 px grid and mirror about y 1088.
- The drop of about 4.5 yalms in each hall is a ledge with its round bay.
- F004: the six columns in the low courts. Those in the north and south halls are 2 px off their traced place, to stay clear of the ledge.

## Moved or left out on purpose
- The traced lines were broken up by wall ornament and false doors. They are joined into long lines, so most lines have new ids instead of the traced ones.
- The end walls of a chamber and its corridor, 4 to 6 px apart, are one wall with the doorway in it.
- Left out: the thinner columns and pillars, low platforms, false doors, the strip outside the great windows, the sea floor.

## Unsure of
- Whether the two platforms in the east hall are lifts, and so whether its ledge should show a way up.
- Whether the closed door at the west end of the west stair, at (1122, 1088), leads anywhere. The data has no floor behind it.
''')
