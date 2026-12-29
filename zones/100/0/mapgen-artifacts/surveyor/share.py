src=open('scratch/slope.py').read().split("    for lim in")[0]
src=src.replace("SAD=","SAD2=")+'''
    q={'A':(243,276,254,284),'B':(273,284,285,292),'C':(251.5,324,263,332)}[k]
    b=(U>q[0])&(U<q[2])&(V>q[1])&(V<q[3])
    print(k,q,'share over 50:',round((S[b]>50).mean(),2),'share walkable in data',round(w[b].mean(),3))
'''
exec(src)
