s=open('scratch/build.py').read()
s=s.replace("    k=side(p.representative_point())\n","")
s=s.replace(">=5.76]\nponds",">=20]\nponds")
s=s.replace("fixed=unary_union([F,S,PO","F=F.union(PO.buffer(2.5).difference(PO).difference(S))\nfixed=unary_union([F,S,PO",1)
s=s.replace('id="floor-fields"','id="floor-1"').replace('id="floor-cave-{k}"','id="floor-{k+1}"').replace('id="context-{n}"','id="floor-{10+i}"')
s=s.replace("idd=f'wall-bridge-{we}'","idd=f'wall-{900+we}'").replace("idd=f'shore-{we}'","idd=f'wall-{700+we}'").replace("idd=f'cave-side-{we}'","idd=f'wall-{800+we}'")
# little stubs of wall beside a cave mouth
s=s.replace("    if s in('-F','-S','FT','BF'):\n","    if s in('-F','-S') and l.length<9: print('stub',s,c);continue\n    if s in('-F','-S','FT','BF'):\n",1)
open('scratch/build.py','w').write(s)
