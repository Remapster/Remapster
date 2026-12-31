import json,re
p='out/decor.svg'; s=open(p).read(); css=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+css+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
p='out/labels.json'; t=open(p).read(); assert t.count('a way to map 9/0;')==1
open(p,'w').write(t.replace('a way to map 9/0;','a way to map 9/103;'))
def e(i,b,t): return {"id":i,"for":["reviewer"],"applies_to":{"box":b},"text":t}
json.dump([
e("lifts-plain",[830,830,1218,1218],"By E-10 the five lifts are plain platforms with the label Elevator, so decor.svg has no shapes. The game map draws no lifts and prints no names; that these are lifts comes from the brief."),
e("elevator-lettering",[738,850,1310,1200],"The five labels have the type door, small, slanted and pale, as E-10 asks. They came so from master and are kept. This replaces the entry of the last run, which said building."),
e("hall-lift-leader",[934,934,1045,1045],"The leader of lift.hall crosses the platform's edge, which is the lift's own, and the hall's wall, the one line more that N-11 allows. The leaders report says it runs along wall-te09d0 for 16 px; in the preview it only crosses that shape twice and runs along no line. The word stands off the dark shaft, as E-10 asks."),
e("hall-not-plain-circle",[964,964,1084,1084],"The game map draws the round hall as one plain closed circle. The drawing shows the ledges, bridge, platform and pit that are there, as the cartographer handed on. No second circle is laid over it: it would close the seven passages."),
e("lift-room-shade",[838,1030,1210,1210],"In the preview the west, east and south lift rooms have a faint darker shade inside, along the wall that closes the old doorway. Nothing in decor.svg or labels.json makes it; it comes with the composed map. I did not look for its cause. The north lift room, which has no closed doorway, shows none that I can see."),
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator's report, map 9/4, round r0

There were no remarks and no open findings for me. The ticket is about the three doorways of the lift rooms that are now closed (elevator-rooms-one-door).

- The closed doorways touch no label and no leader. All five labels keep their places.
- The labels had the type door already, small, slanted and pale, as E-10 asks. That is kept.
- The style block of decor.svg has the classes of today. It has no shapes: the game map shows no landmarks, water or names here, and the brief lists no water.
- The note of the hall's lift named map 9/0. The brief says 9/103, so the note does too. Nothing on the map changes by it.
- The handoff no longer says that the labels have the type building.
- No red arrows: the pit has none (W-12), and I have no feedback that names a one-way door here.

F001 of the earlier run still holds: the lift in the hall has its label.

Unsure of:

- The leaders report flags the hall's leader as running along a wall for 16 px. In the preview it only crosses the platform's edge and the hall's wall, so I left it.
- The west, east and south lift rooms have a faint darker shade along the closed wall in the preview. It is not from my files, and I did not look for its cause.
- The brief lists five drops of 4 yalms at doors of the lift rooms. I drew no arrows there: they lie at the lifts, and the surveyor has the cage floor level with the rooms.
""")
