import re
f=lambda p:set(re.findall(r'<use href="#rm-wood-canopy[^>]*>',open(p).read()))
a,b=f('scratch/before.svg'),f('preview/map.svg')
print(len(a),len(b));print('gone',a-b);print('new',b-a)
