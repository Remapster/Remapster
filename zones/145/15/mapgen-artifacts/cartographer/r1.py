import os,json
r=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/out/'
h=json.load(open(r+'handoff.json'))
for e in h:
    if e['id']=='north-stub-closed':
        e['text']="The pictures show a short way north of the east chamber, and the brief lists it under floor nobody walks. It is left out on purpose (F001): solid stone stands across its mouth, no path reaches it, and the game map does not draw it. The chamber's north wall is closed at y 780."
json.dump(h,open(r+'handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The floor and the two sides of the short way are taken out. The chamber's north wall, part of wall-t6b9aa at y 780, is unchanged and closed.","changed":["floor-3","wall-t90c6f","wall-tba93f"]}],open(r+'replies.json','w'),indent=1)
t=open(r+'report.md').read()
a=t.index("- **The short way north"); b=t.index("- **The walls of the two")
t=t[:a]+t[b:]
t=t.replace("# Giddeus, map 145/15, round r0\n\nThere were no remarks and no findings.\n","# Giddeus, map 145/15, round r1\n\n## This round\n\n- F001: fixed. The short way north of the east chamber is taken out, its floor and both sides. The chamber's north wall stays closed.\n- The brief changed only by the notes of the last round. Nothing else in the drawing changed.\n")
t=t.replace("- The listed passage to 145/0","- The short way north of the east chamber is left out: solid stone stands across its mouth, and the game map does not draw it.\n- The listed passage to 145/0")
open(r+'report.md','w').write(t)
