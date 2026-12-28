s=open('scratch/draw.py').read()
old=s[s.index("    if a>13: o="):s.index("    t.append((i,o))")]
new='''    def hit(cx,r):
        dx=1217-cx; b=dx*c; return -b+math.sqrt(b*b-dx*dx+r*r)
    k=hit(1214,58) if 832+58*s>845 else hit(1216,55)
    o=(1217+k*c,832+k*s)
'''
open('scratch/draw.py','w').write(s.replace(old,new))
