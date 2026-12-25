import json
t=json.load(open('scratch/orig.json'))
f=t['trims'][0]
def c(box,why,**k): return dict(op='cut',**k,box=box,why=why)
f['ops']=[
 c([150,172,314,285],"fixed height: the data counts the field (17 to 24) as reached by no path, so a cut over the floor would sit on far caves. The plateaus (30 up), the great wall and the roof of the way to the tower",h=24.5),
 c([209,157.5,314,172],"the plateaus over the north end of the field and the mouth of the north-west cave",h=24.5),
 c([192,186,204,198],"the ceiling of the way to Delkfutt's Tower",above=3),
 c([209,145,214,157.5],"rock over the north-west cave where it climbs to the field",h=20.5),
 c([143.6,145,209,172],"rock over the north-west cave: its north rooms",h=17),
 c([143.6,172,180,192],"rock over the north-west cave: its south room and the way under the tower",h=17),
 c([168.5,162,174.5,172],"rock over the dip between the two rooms of the north-west cave",h=14),
 c([143.6,168,149,174.5],"rock over the slope from the west way to the south room",h=14.5),
 c([110,158,143.6,174.5],"rock over the west way of the north-west cave",above=3),
 c([302.5,255,306,265],"rock over the south-east cave, going down from the field",h=16),
 c([306,255,316,265],"rock over the south-east cave, going down",h=12),
 c([304,265,316,273.5],"rock over the south-east cave, going down",h=5.5),
 c([296,265,304,273.5],"rock over the south-east cave, going down",h=-1.5),
 c([296,273.5,304,282],"rock over the south-east cave, going down",h=-10),
 c([270,282,306,344],"rock over the two rooms of the south-east cave",h=-14),
 c([270,344,300,362],"rock over the south end of the south-east cave",above=3),
 dict(op='drop',ids=["0:308","0:309","0:310","0:311"],why="Delkfutt's Tower: it hides the last steps of its entrance and a cave way; it stands whole in the trim land"),
]
json.dump(t,open('out/trim.json','w'),indent=1)
l=t['trims'][1]
l['target'].append({"source":"main","level":0,"box":[270,344,300,362]})
l['ops']=[c([270,344,300,362],"rock over the south end of the south-east cave, which the game map draws open; the only change to this trim. Its field target holds no floor the data counts as reached, so without this it targets nothing",above=3)]
json.dump(t,open('out/trim.json','w'),indent=1)
