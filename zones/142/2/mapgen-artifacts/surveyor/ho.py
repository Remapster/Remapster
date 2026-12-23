import json
b=["cartographer","reviewer"]
def r(i,t,box=None):
    d={"id":i,"for":b,"text":t}
    if box: d["applies_to"]={"box":box}
    return d
json.dump([
r("nothing-lost","The cave trim removes only the rock ceiling (all that is more than 2 yalms over the floor). No shape the game map draws is removed. There is one level and there are no rooms."),
r("south-chamber","The green chamber and the straight tunnel to it lie past the exit to Horlais Peak (zone line at map units 321, 280). The game map draws neither: its way fades out at about (328, 292). The trim shows them because the data counts them as reached floor. By 'where floor begins that the game gives no map, the map ends' in common.md they would stay out of the drawing, with a short open way past the exit.",[312,292,346,366]),
r("tunnel-ends","The wall lines close the far ends of the west and north-east tunnels. Both ends lie past an exit: zone lines at (186, 216) to Fort Ghelsba and (322, 200) to Horlais Peak. The walls should be open there. The game map lets the west way fade at about u 178 and the north-east way at about u 336; the data runs on to u 160 and u 355."),
r("small-tunnels-reached","Six narrow side tunnels have reached floor and wall lines, but the game map draws none of them: round (239, 188), (271, 202), (281, 209), (303, 233), (321, 252) and (252, 272), all in map units. They are 2 to 3 map units wide, dead ends with a low ceiling. The floor in them is real."),
r("small-tunnels-unreached","Five more side tunnels show in the picture without a wall line: round (242, 175), (292, 206), (252, 237), (320, 239) and (239, 270). The data has no path into them: their floor starts over a steep rise of about 1 yalm or more. The game map does not draw them either."),
r("pillars","The holes and small closed lines inside the caves are rock pillars from floor to ceiling, cut off 2 yalms up: (219, 230), (230, 218), (266, 230), (282, 232), (282, 245), (260, 186), (251, 204), (261, 251), (309, 260). The game map draws none. Some have a wall line and some do not; that comes from their size and slope, not from a different kind of thing."),
r("chamber-bank","The strip at the south end of the chamber is a bank at the foot of the cliff that no path reaches, the patch brief.md warns of. The wall line is open there for that reason.",[303,352,347,366]),
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 142/2, Yughott Grotto, r0

## Trim

One trim, `cave`. The grotto has one level of floor and no rooms, so one picture shows it all.

One operation: a cut of everything more than 2 yalms over the floor, which takes off the rock ceiling. With 3 yalms the cover also passed (99.3%), but the ceiling of three narrow side tunnels stayed and hid much of their floor. With 2 yalms all reached floor shows (100.0%), and the cover lists no patch that no picture shows. The wall lines hardly changed (7 lines both times), and the tracing settings are the defaults.

Cover: passed.

## Remarks and findings

None this round.

## Unsure

- `south-chamber`: the chamber past the exit to Horlais Peak is in the data and in the picture, but not on the game map. I left it in the trim's target. Whether it is drawn is for the cartographer and the reviewer; the style guide's rule for it is still a proposal.
- `small-tunnels-reached` and `small-tunnels-unreached`: the game map draws no side tunnel. Six can be walked by the data, five cannot. That rests on the slope at their mouths in the data; I did not test it in the game.
- `pillars`: I take the small rock shapes inside the caves for pillars from the heights and the picture from above. I did not look at each one in 3D.
""")
