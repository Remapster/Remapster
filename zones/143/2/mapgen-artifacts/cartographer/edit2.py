import re,json
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<path id="ledge-1[01]"[^>]*/>\n','',s); assert n==2
open(p,'w').write(s)
h=json.load(open('out/handoff.json')); by={e['id']:e for e in h}
R=['decorator','reviewer']
def put(i,box,text,who=R,meant=False):
    e={'applies_to':{'box':box},'for':who,'id':i,'text':text}
    if meant: e['meant']=True
    if i in by: h[h.index(by[i])]=e
    else: h.append(e)
h=[e for e in h if e['id'] not in('narrow-spot-east-open','hall-steps-south')]
put('hall-steps',[1026,726,1087,810],"The hall has a low shelf along its north wall (about 1031 to 1068 by 726 to 737) and one along its south wall (1048 to 1078 by 798 to 809). Each is about 2 yalm high and at most about 10 px wide, so by W-05 (2026-12-30) neither has a line. The two ledges of the last drawing are taken out on purpose; the game map has none either. The shelves stay floor.")
put('boulders-j7-closed-drawn',[1300,826,1328,850],"Both arms end here on purpose (remark boulders-j7-closed), as on the game map: boulders fill the tunnel between them. No floor between, no way through. The way round is the tunnel at (1277, 800).")
put('gallery-north-pale',[1092,822,1150,862],"Nobody reaches the north half of the gallery (remark gallery-north-unreached): its two edges are pale on purpose, and a line at full strength stands along the wooden fence at both ends. Its floor stays. The tunnel from the hall runs on under it.",meant=True)
put('east-bank',[1124,880,1147,955],"The bank east of the channel has no floor link to the rest, and the data gives no way to it. The game map gives it its floor colour. F-03 leaves such a case to an editor: can people get onto this bank, by wading or otherwise? Until that is answered it is drawn at full strength, as before; if nobody can, its lines (wall-20, wall-21) become pale.",['editor','decorator','reviewer'],True)
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/handoff.json','a').write('\n')
open('out/report.md','w').write('''# Palborough Mines, map 143/2, round r0

A run for a regeneration ticket. I went on from the finished drawing and changed three places; the rest is as it was.

## Remarks
- **boulders-j7-closed**, done: the tunnel in J-7 is closed. The arm from the north ends in a rounded wall at y 833 (wall-30), the arm from the south in one at y 844 (wall-31), with no floor between them. The tunnel at (1277, 800) is open, so both parts are still joined. The handoff narrow-spot-east-open is gone.
- **gallery-north-unreached**, done: a line at full strength stands along the fence at both ends of the gallery's north half (wall-33 in the west, wall-34 in the east). North of them the outer edge (wall-12) and the inner edge (wall-15) are marked as unreached and come out pale. The inner edge south of the fences is now wall-32. The floor is unchanged.

## Changed by the newer style guide
- The two ledges in the hall (ledge-10, ledge-11) are taken out. W-05 of 2026-12-30 gives a shelf up to about 2 yalm high and at most 10 px wide, along the foot of a wall, no line of its own. The game map draws none there.

## Left as it was, on purpose
- The lift: no floor of this map lies there.
- The chambers behind the two passages to map 1, which the game map draws: their floor is map 1's.
- The grating at 23.4 yalm and the chamber's wall under the gallery.
- The channel's two sides end open in the rock at y 970, as on the game map.
- The doors _3z8, _3z9 and _3za are 0.1 yalm in size and stand at the machine; I take them for parts of it.

## Unsure
- The bank east of the channel: the data gives no way to it, but the game map colours it as floor. F-03 leaves this to an editor; the question is in the handoff east-bank.
- The shelves in the hall are 10 to 11 px wide at their widest point, and the step up is 1.5 to 2.5 yalm: at the limit of W-05.
''')
