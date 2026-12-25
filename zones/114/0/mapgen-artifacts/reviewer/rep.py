p='out/report.md'; s=open(p).read()
i=s.index('- Drops without a line:'); j=s.index('- Labels:')
s=s[:i]+"""- Drops without a line: I sorted the drops check's list by place. Inside the cliffs, 3 yalms or longer and more than 5 px from a drawn line, what is left is boulders, the tent, the roofs over the tunnel mouths, the tunnels past their drawn ends, the stub south of the middle court, and a few steps of about 1.2 yalms. None needs a line. Round the pond I looked at the pictures instead: the tall ones there are palms. The rest are shorter, close to a drawn line, or outside the cliffs.
"""+s[j:]
open(p,'w').write(s)
