import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/run3.py').read())
b=[]
for a in range(-12,13):
  for c in range(-12,13):
    for r in (-20,-24,-28,-32):
      x,y=1446+a*.5,913+c*.5
      e=ev('ledge-3',x,y,r,.5)
      if e[1] is None or e[0]<2: continue
      h=head('ledge-3',x,y,r,.5)
      if e[2]>=9 and .25<=e[1]<=.8: b.append((r,h,e,x,y))
for r in (-20,-24,-28,-32): print(*sorted([q for q in b if q[0]==r],key=lambda q:-q[1])[:4],sep='\n')
