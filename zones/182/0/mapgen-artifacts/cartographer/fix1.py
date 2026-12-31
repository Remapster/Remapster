s=open('scratch/build.py').read()
a="w(N,'wall-t17cc8',endW,False); w(N,'wall-td38fc',endE,False); w(N,'w',north,False)"
assert a in s
s=s.replace(a,"""w(N,'wall-t17cc8',between(endW,(576,414),(557,466)),False); w(N,'wall-td38fc',between(endE,(1555,414),(1530,466)),False)
w(N,'w',between(north,(1030,203),(1082,190)),False)
LATE=[endW[:3],endW[-2:],endE[:2],endE[-2:],north[:3],between(north,(1082,190),(1101,197))]""")
b="for a,l in pil.items():\n    for i,p in l: w(a,i,p,z=True)\n"
assert b in s
s=s.replace(b,b+"for p in LATE: w(N,'w',p,False,True)\n")
# keep the ids of round r0: the new pieces are numbered after all others
s=s.replace("w(N,'w',p,False,True)\n","w(N,'late',p,False,True)\n").replace("        body+=e+'\\n'","        if 'id=\"late\"' in e: late+=1; e=e.replace('id=\"late\"',f'id=\"wall-{13+late}\"')\n        body+=e+'\\n'").replace("f=n=0;","f=n=late=0;")
open('scratch/build.py','w').write(s)
