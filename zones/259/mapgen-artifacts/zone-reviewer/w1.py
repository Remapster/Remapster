import json
W={'F001':'the end is open between y 1343 and 1361, and the floor runs on and fades; it lines up with the west walk of map 15',
'F002':'the wall at x 724 is open between y 951 and 969, and the floor runs on west and fades; it lines up with the east chamber of map 1',
'F003':'the chamber, its walk, the corridor and the outer wall are drawn where the game map has them; its closed east end is a new finding',
'F004':'water fills the ring round the chamber and joins that of the walk, and six stair lines cross the corridor from x 928',
'F005':'the end past the stairs is open, and the floor runs on and fades as on maps 2 and 15',
'F006':'the water has the colour of the other maps, and the four planted beds stay green',
'F007':'both gates have their two bars, with the way open between them; the plain sides past them are a new finding for the cartographer',
'F008':'all five gates have their two bars, with the way open between them',
'F009':'all eight gates have their two bars, with the way open between them',
'F010':'all three gates have their two bars, with the way open between them; the plain sides past them are a new finding for the cartographer',
'F011':'the four gates now have the drawing of the other maps',
'F012':'the three gates now have the drawing of the other maps; the bars stand 3 px off the wall, which is hardly seen',
'F013':'the five gates now have the drawing of the other maps',
'F014':'the three gates now have the drawing of the other maps, in full length',
'F015':'the four pillars are gone, and the hall looks like those of the other maps',
'F016':'at both crossings the sides are solid in the basin and dashed only under the walk, as on map 13'}
def side(m,cell,box,ids,where):
    return dict(map=f'259/{m}',role='cartographer',cell=cell,box=box,ids=ids,severity='low',category='design',title='The sides of the way past the gates are not dashed',
     text=f'Past the gates at {where} the sides go on as plain lines. On all other maps they are dashed there, because the gate lies over the way, and the other side of each of these gates shows it so. The bars alone did not change it. Right: data-covered="yes" on {", ".join(ids)} (E-02, Z-01). If this map\'s own reviewer has raised the same, one fix answers both.')
new=[dict(map='259/3',role='cartographer',cell='G-7',box=[924,882,964,910],ids=['wall-55','floor-19'],severity='medium',category='correctness',title='The stairs of the north chamber end at a wall',
 text='wall-55 closes the new corridor at x 960, right behind the stairs. Maps 2, 5 and 15 have the same corridor with the same stairs, and all three leave the end open and fading out. In mg view the stairs climb on past the edge here too. My earlier finding gave x 960 as the end of the corridor and did not say that it is open; the game map draws all four closed. Right: open the end between y 887 and 905 and let a short piece of floor run on in context, as map 5 now does (E-01, Z-01).'),
 side(1,'K-6',[1386,672,1414,716],['floor-2','floor-3'],'(1400, 712) and (1784, 1096)'),
 side(10,'H-5',[946,600,974,644],['floor-902','floor-975','floor-1006'],'(960, 640), (1344, 768) and (1344, 1280)')]
json.dump({"format":"remapster-review-delta/1","summary":"All 16 findings are fixed: maps 1 and 15 now meet, the north chamber of map 3 is there, and gates and water look the same on all maps. One thing is left that a player would notice: the stairs of map 3's new corridor end at a wall, where maps 2, 5 and 15 are open. Maps 1 and 10 still lack the dashes past their gates.","new":new,"changes":[{"id":k,"status":"fixed","why":v} for k,v in W.items()]},open('out/review-delta.json','w'),indent=1)
