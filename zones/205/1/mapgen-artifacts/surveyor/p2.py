s=open('scratch/mk.py').read()
s=s.replace("\nfor b,l,h,w in pl:","""
pl+=[([296,225.6,301.8,227.2],-9,-8.6,"south of the tunnel in I-7"),([264,257.6,269.8,259.2],-9,-8.6,"south of the tunnel in H-8"),([232,321.6,237.8,323.2],-9,-8.6,"south of the tunnel in G-10"),
([321.4,232,323,237.8],-17,-16.6,"east of the tunnel in J-7"),([289.4,264,291,269.8],-17,-16.6,"east of the tunnel in I-8"),([289.4,306.2,291,312.2],-17,-16.6,"east of the tunnel in I-10"),([257.4,296,259,301.8],-9,-8.6,"east of the tunnel in H-9")]
ops[1:1]=[{"op":"cut","h":5,"box":[144,176,304,304],"why":"rock slabs at 12, too far from a tunnel for the first cut"},{"op":"cut","h":-10,"box":[304,240,368,304],"why":"rock slabs at -4 round the eastern tunnels, too far from a tunnel for the first cut"}]
for b,l,h,w in pl:""",1); open('scratch/mk.py','w').write(s)
