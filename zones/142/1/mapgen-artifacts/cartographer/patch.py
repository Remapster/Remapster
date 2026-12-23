t=open('scratch/draw.py').read()
t=t.replace("W=(560,1204)","""def rep(a,b,new):
    i,j=R.index(a),R.index(b); assert i<j
    # keep the list length so later indexes hold: repeat the last point, D drops repeats
    k=j-i+1; assert len(new)<=k,(a,len(new),k); R[i:j+1]=new+[new[-1]]*(k-len(new))
rep((1159,949),(1158,958),[(1161,950),(1174,942),(1172,949),(1163,953),(1158,958)])
rep((971,1027),(967,1033),[(973,1027),(971,1034),(972,1046),(967,1034)])
rep((1304,1001),(1305,998),[(1304,1002),(1297,1005),(1290,1003),(1305,998)])
rep((827,1181),(825,1158),[(827,1181),(825,1178),(831,1175),(837,1178),(842,1174),(838,1167),(831,1164),(824,1166),(818,1171),(811,1172),(810,1168),(825,1158)])
W=(560,1204)""",1)
t=t.replace("D=lambda ps,z=False:'M'+' L'.join(f'{x},{y}' for x,y in ps)","D=lambda ps,z=False:'M'+' L'.join(f'{x},{y}' for i,(x,y) in enumerate(ps) if not i or ps[i-1]!=ps[i])")
t=t.replace("[(x-2,y-2),(x+2,y-2),(x+2,y+2),(x-2,y+2)]","[(x-1,y-1),(x+2,y-1),(x+2,y+2),(x-1,y+2)]")
# split points: great-cave spur tip, and the side tunnel's own wall
t=t.replace("s(28,59)","s(28,58)").replace("s(59,66)","s(57,67)").replace("s(66,114)","s(67,114)").replace("s(28,58)","s(28,57)")
t=t.replace("s(347,479)","s(348,479)").replace("s(334,347)","s(334,348)")
open('scratch/draw.py','w').write(t)
