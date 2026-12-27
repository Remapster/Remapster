s=open('scratch/build.py').read()
d="els={}\ndef add(g,e): els.setdefault(g,[]).append(e)\n"
assert d in s
s=d+s.replace(d,"")
open('scratch/build.py','w').write(s)
