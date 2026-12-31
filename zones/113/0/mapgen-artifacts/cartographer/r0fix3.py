p='out/report.md'; r=open(p,encoding='utf-8').read()
a="The change on master is in the decorator's feedback and asks nothing of the walls or floors."
assert a in r
open(p,'w',encoding='utf-8').write(r.replace(a,"The file that changed on master is the decorator's feedback, which is not in my folder; I had no remarks of my own."))
