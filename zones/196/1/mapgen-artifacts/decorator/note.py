import json
n=" The two edge lines are on the decorations layer, because on the water layer the floor covers their outer half unevenly."
p='out/replies.json'; d=json.load(open(p)); d[0]['text']+=n; json.dump(d,open(p,'w'),indent=2)
p='out/report.md'; r=open(p).read(); a="so I followed the description of its pool."; assert a in r
open(p,'w').write(r.replace(a,a+n))
