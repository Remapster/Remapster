import re
s=open('scratch/draw.py').read()
s=s.replace("A={}\n","A={}\nK={}\ndef num(k):\n    K[k]=K.get(k,0)+1\n    return f'{k}-{K[k]}'\n",1)
s=s.replace("def add(a,layer,id_,d,cls):\n","def add(a,layer,id_,d,cls):\n    if id_[:5] in('floor','conte') or 'corridor' in id_: id_=num('wall' if layer=='walls' else 'floor')\n")
open('scratch/draw.py','w').write(s)
