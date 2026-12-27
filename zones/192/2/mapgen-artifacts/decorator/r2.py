import json
pts=[('n',544,1280),('s',544,1344),('nw',489,1257),('ne',599,1257),('sw',489,1367),('se',599,1367)]
t=''.join('<circle id="device-%s" data-layer="decorations" class="rm-f-ink_deco" cx="%d" cy="%d" r="2"/>\n'%p for p in pts)
p='out/decor.svg'; s=open(p).read(); a=s.index('<g id="hall"'); b=s.index('</g>',a)
open(p,'w').write(s[:b]+t+s[b:])
json.dump([{"id":"F003","reply":"fixed","text":"Each of the six platforms now has the dot of 192/1 (circle, r 2, rm-f-ink_deco, on decorations) where the texture shows the device. The two in the middle of the hall stand at y 1280 and 1344, 1 px from the points you gave, so that the dot keeps clear of the ledge at the back of the platform. Steps and ledges are as they were.","changed":["device-"+q[0] for q in pts]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace('rounds r0 and r1','rounds r0 to r2').replace('There were no remarks and no findings.','There were no remarks. One finding, F003, is answered in round r2.')
s+='''
## Round r2
- F003: each of the six platforms in the hall has the dot for its device, as on 192/1. The two in the middle of the hall stand 1 px off the points in the finding, to keep clear of the ledge behind them.
'''
open(p,'w').write(s)
