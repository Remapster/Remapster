s=open('scratch/build.py').read()
s=s.replace("(x,800 if x==892 else 801)","(x,800)").replace("895:1165,909:1151","895:1166,910:1151").replace("(913,909)","(913,910)")
open('scratch/build.py','w').write(s)
for p in ('out/replies.json','out/handoff.json','out/report.md'):
    t=open(p).read()
    t=t.replace("They leave 14 px open","They leave 15 px open").replace("the width of the doors;","the doors' 14.4 px on whole px;").replace("each side, 14 px open","each side, 15 px open").replace("true width, 14 px,","true width, 15 px,")
    open(p,'w').write(t)
