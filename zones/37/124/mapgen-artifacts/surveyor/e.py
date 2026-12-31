import json,re
p='out/trim.json';d=json.load(open(p))
names=set()
for l in open('scratch/meshes.txt'):
    f=[x.strip() for x in l.split('|')]
    if len(f)>2 and re.match(r'0:\d+$',f[0]): names.add(f[1])
print(sorted(names))
u=d['trims'][1]
drop=[n for n in sorted(names) if re.match(r'si_hall|_id_hall|si_tua_brst2|si_tua_co3|si_brst2|si_co3|si_tua_gate|si_tua_wall|jo_cover|door|si_cr|si_wp_gate|si_sroom',n)]
u['ops'].append({"op":"drop","names":drop,"why":"the halls, small rooms and doors that the halls trim already shows; the low cut leaves only torn pieces of them here"})
# the collision sheet is a square, the drawn shaft a hexagon in it
c=[]
for x in ([217,223.5],[235.5,242]),([270,276.5],[288.5,295]):
    pass
u['exclude']=[{"source":"main","box":b,"h":[138,157.5]} for b in (
 [217,308,223,314.5],[217,327.5,223,334],[236,308,242,315],[236,327,242,334],
 [270,308,276,315],[270,327,276,334],[289,308,295,314.5],[289,327.5,295,334],
 [223,308,226.5,312.2],[223,329.8,226.5,334],[232.5,308,236,312.5],[232.5,329.5,236,334],
 [276,308,279.5,312.5],[276,329.5,279.5,334],[285.5,308,289,312.2],[285.5,329.8,289,334])]
json.dump(d,open(p,'w'),indent=1)
