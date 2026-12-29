import re
s=open("scratch/mk.py").read()
a=s.index("for b,h in (([227.7"); b=s.index("for b,h in (([250,202")
s=s[:a]+'''for b,h in (([227.7,202,235,208],21.7),([227.7,208,229.2,209.7],25),([229.2,208,235,209.7],25.5),([227.7,209.7,229.6,214],27.5),([229.6,209.7,231.2,214],30.6),([231.2,209.7,250,214],34)):
    ops.append({"op":"cut","h":h,"box":b,"why":E})
'''+s[b:]
s="\n".join(l for l in s.split("\n") if '"above":1.5' not in l)
open("scratch/mk.py","w").write(s)
