p='out/report.md';r=open(p).read()
assert r.count('(taken out in this run)')==1
open(p,'w').write(r.replace('(taken out in this run)','(taken out in the run before this one)'))
