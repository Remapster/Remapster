import json
S='out/'
def e(i,f,t,b,**k): return dict(id=i,**({'for':f}),text=t,applies_to={'box':b},**k)
D,R,E='decorator','reviewer','editor'
h=[
e('exits-by-hand',[D,R],'The data has no zone line here, so the check finds no exit and calls the whole floor an island. Both exits are set by hand: Promyvion - Dem at the open east end of the corridor, and Konschtat Highlands on the round platform in the west, where the hall wall stays closed because no way leads out there.',[526,850,1530,1198],meant=True),
e('marker-places',[D,R,E],'Two markers set by hand look out of place. The zone marker at 1334,1087 lies outside the corridor, whose floor ends at y 1046. The teleporter marker at 965,1087 stands in a corner of the hall, while the data has an event box on the round platform at 635,1024. No floor was drawn for the first one. Where do they belong?',[960,1080,1340,1094]),
e('corridor-gate',[D,R,E],'A honeycomb gate stands across the corridor at x 1433 to 1443. The data has no door there, but the way to Promyvion - Dem lies behind it, so the corridor is drawn open and no line crosses it. Does this gate open in the game? If it never does, does the map end at it? If it opens and shuts, it could become a marker.',[1430,1000,1446,1048]),
e('stairs',[D],'Two flights, both left as plain floor. The big stairs climb east from x 865 to about 962, between the two side walls (y 1006 to 1042). Short steps climb west from x 688 to about 664, up to the round platform (y 1013 to 1035).',[660,1002,964,1046]),
e('machines',[D,R],'Two machines. The closed outlines at 923,960 and 923,1088 are only their tall back pieces. The low discs west of them, middle 894,960 and 894,1088, about 14 px in radius, are plain floor and need a landmark to make sense. The doors _0e5 and _0e6 of the data are half a yalm in size and sit on the front of the back pieces: no doorways, so no opening.',[872,932,940,1116]),
e('side-recesses',[D,R],'The dark recesses north and south of the landing are left out. A sill 2.3 yalm high keeps people out from the hall, and on the landing side stands a rim about 1 yalm high. The hall wall runs along the sill. Not tried in the game.',[990,940,1040,1108]),
e('platform-ledge',[D,R],'The ledge round the west platform is open at the steps; its two ends at x 696 are the ends of the low rails and are free on purpose. The same holds for the side walls of the big stairs at x 859. No red arrow is needed at either, as stairs lead back up in the same hall.',[603,990,862,1058]),
e('ground',[R,E],'The whole map is drawn as natural ground with natural walls, though the traced lines came as built: floor and walls are rough pale stone with no tiles or bricks. The hall is very regular, so built lines could be argued for.',[526,850,1530,1198]),
]
json.dump(h,open(S+'handoff.json','w'),indent=1)
open(S+'report.md','w').write('''# Hall of Transference, map 14/2, round r0

There was no feedback and no finding to answer, and there is no game map to compare with. Shapes come from the traced lines, the height map and the 3D views.

## Drawn

- The hall, with its wall and half-columns as traced, four round columns and the back pieces of the two machines.
- The round platform in the west (about 1.8 yalm high) with its ledge, open at the steps.
- The big stairs and the landing as plain floor between their side walls, up to the door _0e1, which is open at its true width.
- The corridor east, open at its end and fading towards Promyvion - Dem.

## Moved or left out on purpose

- The traced lines across the top of the big stairs and across the foot of the platform steps are gone: people walk there.
- The traced line across the corridor at the honeycomb gate is left out, as an exit lies behind it.
- The two dark recesses beside the landing are left out; the hall wall runs along their sill.
- The corridor walls run straight past nooks and narrowings of 2 to 4 px.
- The hollow under the stairs is not drawn.

## Unsure

- Whether the honeycomb gate at x 1433 to 1443 opens. If it never does, the map may have to end there.
- The hand-set markers at 1334,1087 (outside the corridor) and 965,1087 (a corner of the hall) look misplaced.
- Natural or built: I drew rough stone as natural; the hall is regular enough that built lines could be argued for.
- Whether people can get from the landing into the side recesses.

## What the checks still report

- One island: the data has no zone line, so the check knows no exit.
- Doors _0e5 and _0e6 shut: they are half-yalm parts of the machines.
- Two loose ends at the platform rails, free on purpose.
- Drops: the corridor's last 32 px, where compose draws the walls; the gate; and the edges of the side recesses.
''')
