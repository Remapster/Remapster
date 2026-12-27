import json
W={ 'F001':'No outline has data-pit; the brown fill is gone and the lines are whole.',
'F002':'All eight basins have the pond colour up to their line, like those of 56/4, 56/5 and 56/9.',
'F003':'water-1 to water-4 have the pond colour; the ravine keeps that of water and still matches 56/7.',
'F004':'The basin and both pools have the pond colour; the lake keeps that of water, as on 56/10.',
'F005':'The west basin and the pools at both bridges have the pond colour; the sea and the lake shared with 56/8 keep theirs.',
'F006':'Both banks have an arrow across the ledge, head on the lower floor.',
'F007':'Both banks have an arrow across the ledge. The west head is tight between rock and wall, but reads well.',
'F008':'All four banks have an arrow across the ledge, clear of the water.',
'F009':'Both banks have an arrow across the ledge, clear of the water.',
'F010':'Both banks have an arrow across the ledge, clear of the water.',
'F011':'All four banks have an arrow. The heights give no easier way up at the south one, so its arrow is right too.',
'F012':'The north bank has its arrow, between the rock and the wall.',
'F014':'All fourteen rims are wall lines now, like those of the other maps.',
'F015':'All four ways past have dashed sides, as on 56/1, 56/3 and 56/5.',
'F016':'The way past has dashed sides, as on 56/2.',
'F017':'All three ways past have dashed sides, as on 56/7 and 56/10.',
'F018':'All four doors have two short walls and an open way between them.',
'F019':'Both doors have two short walls and an open way between them.',
'F020':'The door has its two short walls; the tunnel leaves little room, so they are small.',
'F021':'The door has its two short walls and an open way between them.',
'F022':'The door has its two short walls and an open way between them.',
'F023':'Both doors have two short walls and an open way between them.',
'F024':'All three doors have two short walls and an open way between them.',
'F025':'The dashes are gone; both bridges show plain planks, as on the other maps.',
'F027':'Both decks have full lines.'}
ch=[dict(id=k,status='fixed',why=v) for k,v in W.items()]
ch+=[dict(id='F013',status='accepted',why="The west bank has its arrow. The north-east one has none: there its head would meet the pools or another arrow, and the hall already shows three."),
 dict(id='F026',status='accepted',why="Both rocks stand where 56/8 has them, in nearly the same shape and size. Their lines are half as strong as on 56/8; in water nobody reaches from this side that is fine (S-02).")]
ch.sort(key=lambda c:c['id'])
t="This deck line got data-unreached since the last review and is half as strong now. The same decks without stairs are drawn in full on 56/1, 56/7, 56/8 and 56/10, and 56/8 took the mark off in this round. F-03 is for a whole part of a map nobody reaches, not for a deck in a chamber people walk in. Take data-unreached off "
new=[dict(map='56/3',role='cartographer',cell='I-10/a1',box=[1093,1238,1113,1268],ids=['ledge-t8a7b4'],severity='low',category='design',title='A deck without stairs has turned pale, on other maps it is full',text=t+'ledge-t8a7b4.'),
dict(map='56/6',role='cartographer',cell='F-7/d1',box=[806,844,827,874],ids=['wall-76','wall-85'],severity='low',category='design',title='Two decks without stairs have turned pale, on other maps they are full',text=t.replace('This deck line got','These two deck lines got').replace('and is half','and are half')+'wall-76 and wall-85. Also in: H-10 (wall-85, at 966,1240 to 984,1266).')]
def cell(b):
    x,y=(b[0]+b[2])/2-64,(b[1]+b[3])/2-64
    return f"{chr(65+int(x//128))}-{int(y//128)+1}/{'abcd'[int(x%128//32)]}{int(y%128//32)+1}"
for n in new: n['cell']=cell(n['box'])
print([n['cell'] for n in new],cell([966,1240,984,1266]),len(ch))
json.dump({"format":"remapster-review-delta/1","summary":"The ten maps now look drawn by one hand: basins, arrows, sides of passages, inner doors and bridges are alike, and every passage is still open and in line on both sides. All 27 findings are settled. Three decks without stairs on 56/3 and 56/6 have turned pale, while the other maps draw them in full; that is a blemish.","new":new,"changes":ch},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 56 (Periqia)

Looked at: the nine changed maps whole, all 26 places where maps meet from both sides, the halls with a rope bridge, the inner doors, and what changed in each drawing. 25 findings are fixed, 2 accepted. Two new ones, both low.

## Unsure

- **Decks without stairs.** 56/3 and 56/6 made them pale in this round, 56/8 made them full because I asked for it. A role or reviewer of 56/3 and 56/6 may have had a reason from F-03. I hold to the full line, as most maps have it; the editors may want to say which.
- **Arrows at the one-way drops.** Whether people can really step off the banks was not tested in the game. If they cannot, the arrows of all eight maps with such halls go.
- **North-east bank of the west hall on 56/9.** It is a one-way drop without an arrow, for want of room.
- **Rocks in the lake.** 56/10 draws them with paler lines than 56/8.
""")
