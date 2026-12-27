import json
C=[]
def c(i,s,w): C.append({"id":f"F{i:03d}","status":s,"why":w})
c(1,'fixed','Tenth Floor stands under the title at about (1024, 413), in the same style and place as the floor names of 158/2 and 158/3.')
c(2,'fixed','Laid floor and built walls with clean curves; beside 158/1 and 158/3 it now looks like the same tower. The holes are still filled.')
c(3,'fixed','The ring is laid floor between two clean circles, like the ramps of the other maps, and the pit is still filled.')
c(4,'fixed','Ring and passage are laid floor with a clean circle and straight sides, open to the east at the same place as on 158/6.')
c(5,'fixed','Hall, corridors and ring are laid floor with built walls, in one style with 158/1 to 158/3; all ways are open.')
c(6,'fixed','The shaft is a filled hole up to its line, as on 158/6.')
seen=' I judged from above and from too far off.'
c(7,'withdrawn','I was wrong: from eye height the way up to the platform shows clear risers and treads, and the ramps have the same build as those of the other maps.'+seen+' F-08 asks for the lines, so they stay.')
c(8,'withdrawn','I was wrong: looking uphill from (795, 1205) the level treads and upright faces show.'+seen+' The lines stay.')
c(9,'withdrawn','I was wrong: the reply measures level treads with drops of about 0.24 yalm, and I find the same pattern on the ramps of 158/4, 158/5 and 158/6.'+seen+' The lines stay.')
c(10,'withdrawn','I was wrong: from (1000, 985) low over the floor the steps show, and the heights stay level for 4 to 7 degrees and then rise by about 0.25 yalm. The lines stay. What is missing are those on 158/6, a new finding.')
c(11,'withdrawn','I was wrong: from (1052, 1052) low over the floor the risers stand one behind the other. The lines stay. What is missing are those on 158/6, a new finding.')
c(12,'withdrawn','I was wrong: from (1080, 1024) looking east the risers run across the whole corridor. The lines stay.')
c(13,'fixed','The ring and passage have the same plain floor colour as the ramps of 158/4 and 158/6.')
c(14,'fixed','The outline is as pale as on the other maps.')
c(15,'fixed','Both parts of the outline are as pale as on the other maps.')
c(16,'fixed','The platform is open to the north-east with two side walls, the same shape as on 158/1. Its steps, which I had wrongly asked to leave out, are a new finding.')
N=[dict(map='158/6',role='decorator',cell='H-8',box=[973,973,1075,1075],ids=['floor-2'],severity='medium',category='missing',title='The turning stairs have no step lines',
 text='The ring round the shaft is plain floor here, while 158/4 and 158/5 show the same stairs with step lines all round, so a player takes it for a flat gallery. My earlier findings called these ways smooth; that was wrong. The steps are real here too: ./mg view 158 6 --at 1052,1052 --yaw 235 --height 47.6 --pitch -8 --fov 60 --filter detail shows the risers one behind the other, and so does --at 1066,1040 --yaw 215 --height -17.3 from the foot. 42 px from the centre, the heights of turn3 and turn5 stay level for 4 to 7 degrees and then rise by about 0.25 yalm, at the same angles as on 158/4 and 158/5. Right (F-08): thin rm-s-stair lines across the ring on the layer stairs, from the shaft\'s line (radius 19 px) to the outer wall (radius 51 px), about 36 round the whole ring as on 158/5. The lines in the corridor stay.'),
 dict(map='158/3',role='decorator',cell='F-10',box=[816,1210,838,1232],ids=['warp-platform'],severity='low',category='missing',title='The short flight up to the platform has no step lines',
 text='The same platform on 158/1 has four step lines between its two side walls (stair-warp-1 to -4); here the way up is plain. I had asked to leave them out, which was wrong: the flight has real steps, as the reply to F016 says too. Right (F-08, Z-01): four short rm-s-stair lines across the way between the two side walls, as on 158/1, turned to this way up.')]
json.dump({"format":"remapster-review-delta/1","summary":"The six maps now look like one hand: laid floor, built walls, one pale tower outline and a name on each of the three floors, and the passages still fit. The low steps of the ramps are real, so the findings against their lines are withdrawn. The turning stairs of 158/6 are now the ones that lack them.","new":N,"changes":C},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write('''# Zone review r1, zone 158

10 findings fixed, 6 withdrawn, 2 new: 1 medium (158/6), 1 low (158/3).

**My mistake in r0.** I took the ramps for smooth and asked for their step lines to go. The roles showed that they have low steps of about 0.25 yalm. I looked again from eye height and measured 158/4, 158/5 and 158/6, and they are right. The lines stay, and 158/6 needs them too.

## What I am unsure of

- **Low steps.** Each riser is only about 0.25 yalm. The style guide says stairs are drawn and names no smallest height. If the editors want such low steps plain, it should be so on all six maps.
- **Raised platform.** On 158/1 it has a soft shadow at its foot, on 158/3 none, as the one is a ledge and the other a landmark. I raised nothing.
- **Laid or natural stone.** The stone has no joints. All six maps now show it as laid; the editors may see it otherwise.
- **The lift.** It seems to stop just above the ramp of 158/4, on the last turn, which belongs to 158/1. Only 158/1 has the name "Elevator".
- **Shafts.** 158/4 has the darker pit and the others holes, as no walked floor shows under 158/4 in the data. On 158/1 the middle of the south-east stairs is unfilled, as its floor joins the entrance.
- **Ways on.** The data does not show how people get from the foot of 158/4 to 158/5, or where the five open corridors of 158/6 lead.
''')
s=open('out/review-delta.json').read()+open('out/report.md').read()
import re; print(len(C),re.findall(r'\bart\b',s))
