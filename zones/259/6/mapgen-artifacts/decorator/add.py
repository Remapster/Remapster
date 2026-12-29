import re,subprocess
s=open('drawing.svg').read()
d=lambda i: re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s).group(1)
p=d('wall-td8fcd')+' L'+d('wall-t0389f')[1:]+' Z '+d('wall-tdac84')+' '+d('wall-tfcd31')
els=[('basins','<path id="water-basins" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="%s"/>'%p)]
for i,dd in (('gate-south-w','M932,1420 L971,1420 L971,1428 L932,1428 Z'),('gate-south-e','M989,1420 L1028,1420 L1028,1428 L989,1428 Z'),
 ('gate-east-n','M1360,992 L1368,992 L1368,1031 L1360,1031 Z'),('gate-east-s','M1360,1049 L1368,1049 L1368,1088 L1360,1088 Z')):
  els.append(('passages','<path id="%s" class="rm-f-paper rm-s-building" data-layer="landmarks" d="%s"/>'%(i,dd)))
for g,e in els:
  r=subprocess.run(['./mgpy','svgq.py','add',g,e],capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-500:])
