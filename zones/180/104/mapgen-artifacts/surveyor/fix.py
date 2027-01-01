p='out/handoff.json';s=open(p).read()
a="The data has the exit z506 to Ru'Aun Gardens behind it, and z507, which leads inside this zone, just before it."
assert a in s
s=s.replace(a,"No floor lies behind it. The exit z506 to Ru'Aun Gardens is marked in the corridor, at 366, 301, about 10 yalms west of the door and facing it; z507, which leads inside this zone, is at 353, 297. The door is the only way out the shapes show.")
s=s.replace('[408, 300, 420, 326]','[350, 290, 420, 326]')
open(p,'w').write(s)
p='out/report.md';s=open(p).read()
a="The door in the east is closed in the data's shapes, but an exit lies behind it."
assert a in s
s=s.replace(a,"The door in the east is closed in the data's shapes. The exit z506 is marked in the corridor, about 10 yalms before the door, and faces it.")
open(p,'w').write(s)
import json;json.load(open('out/handoff.json'));print('ok')
