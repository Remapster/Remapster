p='out/review-delta.json'; s=open(p).read()
a="Move mountain.east about 20 px east, or make it a little smaller, so that the feet only meet; keep it clear of wall-70 and wall-71."
b="There is no room to move mountain.east further east, as wall-71 stands at x 1165. Make both a little smaller instead: mountain.main about 120 px wide from x 948, mountain.east about 90 px wide with its right side where it is, so that the feet only meet near x 1068."
c="Move the palm about 5 px east; it then still stands clear of palm.11 and the glade."
e="Make the palm about 5 % smaller and move it about 3 px east, so that the frond ends before the line; keep it clear of wall-44 and palm.11."
assert a in s and c in s
open(p,'w').write(s.replace(a,b).replace(c,e))
