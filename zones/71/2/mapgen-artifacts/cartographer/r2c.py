s=open('scratch/build.py').read()
a="        for x in (892,913): w(m([(x,800),(x,819)]),'walls-hidden')\n        for a,b in ((892,895),(913,909)): pier(T(m([(a,804),(b,804)])))\n"
assert a in s
# the side line runs out to the pier's end and back; the id is chosen by the plain side
s=s.replace(a,"        for x,b in ((892,895),(913,909)):\n            w(m([(x,800),(x,819)]),'walls-hidden')\n            i=out[-1]; out[-1]=i[:i.index(' d=')]+f' d=\"{path(T(m([(x,800),(x,804),(b,804),(x,804),(x,819)])),0)}\"/>'\n")
open('scratch/build.py','w').write(s)
