s=open('scratch/group.py').read()
s=s.replace("S=float(sys.argv[1])","""S=float(sys.argv[1])
STEEP=[(249,241,256,253),(288,241,296,253),(256,211,272,224),(341,262,352,277)]
def steep(b): return any(b[0]<z[2] and b[2]>z[0] and b[1]<z[3] and b[3]>z[1] for z in STEEP)""")
s=s.replace("            b,h,t,n=u" ,"").replace("u=U(C[i],C[j]); b,h,t,n=u","u=U(C[i],C[j]); b,h,t,n=u\n            if steep(b): continue")
s=s.replace("+ops\n","+ops+[{\"op\":\"notfloor\",\"box\":[215,314,222.5,326],\"h\":[-5.5,20],\"why\":\"ledges and top of the shrine's tower, over its platform: nobody gets up there\"}]\n")
s=s.replace("json.dump(t,","T['ops'][0]['above']=float(sys.argv[3])\njson.dump(t,")
open('scratch/group2.py','w').write(s)
