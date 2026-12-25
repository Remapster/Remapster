import json
s=open('scratch/build.py').read()
s=s.replace("{870:1190,934:1126}","{870:1190,934:1126,895:1151,909:1165}",1)
# piers of the gates, ids after the last one used so that no other id moves
s=s.replace("def group(","PIER=[16]\ndef pier(p):\n    PIER[0]+=1\n    out.append(f'<path id=\"wall-{PIER[0]}\" data-layer=\"walls-hidden\" class=\"rm-s-wall_built\" d=\"{path(p,0)}\"/>')\ndef group(",1)
s=s.replace("        for x in (892,913): w(m([(x,800),(x,819)]),'walls-hidden')\n","        for x in (892,913): w(m([(x,800),(x,819)]),'walls-hidden')\n        for a,b in ((892,895),(913,909)): pier(T(m([(a,804),(b,804)])))\n",1)
open('scratch/build.py','w').write(s)
