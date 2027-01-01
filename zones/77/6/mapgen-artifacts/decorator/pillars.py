import subprocess,sys
for r,cx,cy in (('g-3',864,384),('i-5',1120,640),('l-8',1504,1024),('i-11',1120,1408),('g-13',864,1664)):
    s=''.join('<circle id="pillar-%s-%s" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="%d" cy="%d" r="5"/>'%(r,q,cx+29*x,cy+29*y)
      for q,x,y in (('nw',-1,-1),('ne',1,-1),('sw',-1,1),('se',1,1)))
    p=subprocess.run(['./mgpy','svgq.py','add','room-'+r,s],capture_output=True,text=True)
    print(p.stdout,p.stderr)
    if p.returncode: sys.exit(1)
