import json
p='out/review-delta.json'; t=open(p).read().replace('gone at about y 1201','gone at about y 1205').replace('runs to about y 1215','runs to about y 1217'); json.loads(t); open(p,'w').write(t)
p='out/report.md'; s=open(p).read(); i=s.index('- Drops:')
s=s[:i]+"- Drops: the finding covers the two at the rock. The three tallest others are at the ice doorways, where the floor runs through. The rest are 1.0 to 1.7 yalm, most of them 1 to 4 yalm long, on the uneven banks at the tunnel walls and on small rocks. I judged those from the list and the cell pictures, not each in 3D.\n"
open(p,'w').write(s)
