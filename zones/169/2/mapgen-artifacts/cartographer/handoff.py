import json
D,R,S='decorator','reviewer','surveyor'
o=[]
def h(i,f,t,b,m=False):
    e=dict(id=i); e['for']=f; e['text']=t; e['applies_to']={'box':b}
    if m: e['meant']=True
    o.append(e)
h('terraces',[D,R],'Both big halls step down from the walkways to the channel in the middle. The low kerb walls (about 1 yalm) and the 1.2 yalm step between the two terraces of each bay have no line: the step has gaps people walk through, about 3 px wide, too narrow to show.',[1219,1053,1277,1123])
h('terraces-west',[D,R],'As in terraces, for the west hall.',[797,1219,867,1277])
h('channel-one-way',[D,R],'The channel in the big halls has a whole line on each side: at the gaps in its kerb the floor still drops 2.2 yalms, so people get down but not back up there.',[1240,1047,1256,1129])
for n,b in (('east',[1174,1046,1322,1130]),('west',[790,1174,874,1322])):
    h('arches-'+n,[D,R],'The bays and the channel are no islands: low arches lead under the walkways, drawn as short faint lines on walls-hidden. The corner floors are reached by the short stairs from the middle walkway.',b,True)
for n,b in (('north-west',[854,982,938,1066]),('south-east',[982,1110,1066,1194])):
    h('pits-'+n,[D,R],'The four sunken floors of this round hall lie 2 to 5 yalms under the walkways. The data finds no way to them, so they are closed. Two are a little cut by the broken corner with the roots, which is floor.',b,True)
for i,b in enumerate(([995,859,1001,869],[919,1307,925,1317],[1115,918,1125,925],[795,1123,805,1129],[1115,1111,1125,1117])):
    h(f'sump-{i+1}',[D,R],'The end of the channel, 2 yalms deeper than the rest, before a grating.',b,True)
h('under-ramp',[D,R],'The ramp lies over the lower corridor, wall on wall, so the corridor has no dashes of its own there. The corridor goes on under the ramp from (997, 1050) to the round room at (1056, 1056). Its west end wall at x 990 is left out: it would cross the way from the middle hall onto the ramp.',[988,1046,1075,1075])
h('small-corner-under-ramp',[R],'The corner of the lower round room south-west of the ramp is part of that room; the ramp covers the floor between them.',[1037,1062,1050,1075],True)
h('unreached-tunnels',[D,R],'The data finds no path here, so the lines are at half strength. The game map does not draw these tunnels, nor the other deep ones.',[461,1050,776,1267])
h('unreached-basin',[D,R],'As in unreached-tunnels.',[888,1229,947,1267])
h('crossing-ways-on',[R],'The ways on of two passages to map 1 cross here, one at -15.9 and one at -21.5. Both fade out where they meet.',[730,986,768,1024])
h('stairs-halls',[D],'Stairs seen in the east hall: on the walkways beside the channel and on the middle walkway, and the four short flights at (1200, 1081), (1200, 1095), (1296, 1081) and (1296, 1095), going away from the middle walkway down to the corner floors.',[1174,1046,1322,1130])
h('stairs-west-hall',[D],'The same stairs in the west hall; the short flights are at (825, 1200), (839, 1200), (825, 1296) and (839, 1296).',[790,1174,874,1322])
for n,b,t in (('north',[934,856,955,863],'down to the west'),('south',[965,1313,986,1320],'down to the east'),('west',[806,1051,834,1061],'down to the west'),('middle',[1126,1179,1154,1189],'down to the west'),('east',[1179,958,1189,986],'down to the south')):
    h('stairs-canal-'+n,[D],'Stairs from the walkway into the channel, '+t+'. They are why the ledge is open at the foot.',b)
h('stairs-round',[D],'Two curved flights run round the middle platform, from the north-west walkway up. The short bent line is the platform edge above them. The same in the other round hall, turned by 180 degrees, round (1024, 1152).',[881,1009,903,1031])
h('furnished-room',[D,R],'People walk through this room, so it is floor with walls. The short line in it is the edge of a wooden loft, 2.9 yalms up, with its stairs at the south end; the east door is on the loft.',[991,979,1006,1005])
h('warp-pads',[D],'A warp pad stands in the middle of the round rooms at (1056, 928) and (1056, 1056); the second lies partly under the ramp. No line drawn.',[1049,918,1063,932])
h('basins',[D],'Each round basin at the end of a deep tunnel has a round fixture about 12 px wide in the middle, 2 yalms high: (864, 736), (1248, 1248), (1056, 1376), (928, 1248), (672, 1248), (480, 1120), (480, 1184). No line drawn.',[845,717,883,755])
json.dump(o,open('out/handoff.json','w'),indent=1)
