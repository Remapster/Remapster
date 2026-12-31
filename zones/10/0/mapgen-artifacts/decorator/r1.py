import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='north-end-open']
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a="- The north arm ends in an open arch without an exit. It may be the real way in from Pso'Xja.\n"
assert a in s
s=s.replace(a,"- The north arm is closed with a wall line since r1 (F001), as the data has no exit there. In 3D it is an open arch, so it may still be the real way in from Pso'Xja.\n")
s=s.replace("round r0\n","rounds r0 and r1\n",1)
s+="\n## Round r1\nThe floorplan changed in one place: a wall line closes the north arm at x 1052. The stairs there start 10 px inside it and stay as they were. Stairs and label are unchanged.\n"
open(p,'w').write(s)
