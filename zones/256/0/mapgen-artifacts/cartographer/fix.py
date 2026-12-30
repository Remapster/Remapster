p='out/report.md';s=open(p).read()
a="were listed and compared with the heights. The rest lie in the gold halls, on ground nobody reaches or at crates."
assert a in s
s=s.replace(a,"were listed. By their places, the rest lie in the gold halls, on the cliffs and shore round the harbour, or along Big Bridge past the exit; none of them was looked at one by one.")
open(p,'w').write(s)
