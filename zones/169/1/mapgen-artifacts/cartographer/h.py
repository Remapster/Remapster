import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id'] not in('bridge-water','sump-west','sump-south','north-bed','hall-small-water')]
W=["decorator","reviewer"]
h+=[
{"id":"canal-is-dry","for":W,"text":"As the editors' remark canal-is-dry asks, there is no water on this map: fill no pond, draw no shore. The canal bed is plain floor and runs on under the three small bridges at (992,800), (1120,928) and (1184,1056). The brief's tables Water and Hollows with water do not hold here, the 20 small hollows in the hall included; the remark goes before W-12."},
{"id":"dry-end-west","for":W,"meant":True,"applies_to":{"box":[917,729,927,743]},"text":"The sunk west end of this canal, 919,731 to 925,741, is plain dry floor behind a line at x 925, where an unseen wall stops people. Nobody gets in; it is no pond and no pit."},
{"id":"dry-end-south","for":W,"meant":True,"applies_to":{"box":[1109,1113,1119,1127]},"text":"The sunk west end of this canal, 1111,1115 to 1117,1125, is plain dry floor behind a line at x 1117, where an unseen wall stops people. Nobody gets in; it is no pond and no pit."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Cartographer's report, 169/1 Toraimarai Canal, r0 of the regeneration run of 2026-12-31

## Remark canal-is-dry, done

- The canal bed is plain floor again under the three small bridges, at (992,800), (1120,928) and (1184,1056). The six shore lines are gone.
- The two sunk canal ends, at (922,736) and (1114,1120), are floor again, each behind its one line at x 925 and x 1117, as before the ponds were drawn.
- The handoffs bridge-water, sump-west, sump-south and north-bed are taken out, and hall-small-water with them. New: canal-is-dry, dry-end-west and dry-end-south.

## Remark exit-ways-apart, kept as the last run drew it

- Looked at again beside the game map: the way past z4p0 runs straight south and fades out at y 712, and nothing joins or crosses it.
- The landing past z4p6 fades out to the west. Its floor ends at x 750, 2 px short of the 748 in the remark, so that the fade keeps clear of the other way's wall.

## The rest

- Nothing else in the drawing is changed.

## Unsure

- The two sunk ends: the lines at x 925 and x 1117 follow unseen walls in the data. That nobody gets past them is not tried in the game.
- z4p6: that people only drop down there is judged from the shapes.
- From before: the narrow canals have plain walls and not the dashed sides of E-08; the low walls in the hall's middle basin, a step of 1.1 yalm, are left out, though W-05 could ask for them; compose bends the wall slightly where the way past z4p4 turns; the way to 169/2 at (1088,1184) stays nearly plain in tone.
""")
