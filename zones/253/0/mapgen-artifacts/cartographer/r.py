p='out/report.md'; s=open(p).read()
s=s.replace("Still unsure: the points",'Still unsure: door _712 is in the data at (812, 1192), beside the new tunnel end, but its foot is at 114 yalm and the tunnel floor at about 34, so I drew no opening for it. `svgq doors` calls it narrow. Also the points',1)
open(p,'w').write(s)
