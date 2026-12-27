p='out/handoff.json';s=open(p).read()
a="join them along the banks in the texture and height maps."
assert a in s
s=s.replace(a,a+" The setting also drops the lines at three sides of the Crag of Holla: draw its outline from the texture map.")
open(p,'w').write(s)
p='out/report.md';s=open(p).read()
a="and 6% of the length with them."
assert a in s
s=s.replace(a,a+" It also drops the lines at three sides of the Crag of Holla, which the handoff says.")
open(p,'w').write(s)
