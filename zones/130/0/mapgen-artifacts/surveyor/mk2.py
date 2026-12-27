import json
t=json.load(open('out/trim.json'))
nf=[o for o in t['trims'][0]['ops'] if o['op']=='notfloor'][:8]
nf[0]["why"]="invisible sheets at -3 yalm under the four side groups of islands: no texture, nothing is drawn there, the sky shows"
nf.append({"op":"notfloor","box":[215,267,297,303],"h":[27,29.5],"why":"invisible sheet at 28 yalm under the island before the shrine and its bridge: nothing is drawn there, the sky shows"})
plants={"op":"drop","names":["_*"],"why":"trees, bushes, ivy and grass (all meshes named _tu_, _dd_, _da_, _tw_ and so on): they hide the lawns and courts"}
shards={"op":"drop","names":["lnd_a","lnd_b"],"why":"small islands of rock floating in the sky: no floor, and the game map draws none"}
keep={"op":"keep","names":["isid_unt*","twr_sid_*","osid_cen_pb_m","pip_*","m_bri_wl_00","m_bri_wl_01","bri_wl_00_h","bri_wl_01_m"],"why":"the ring round the shrine, its spokes, the two pipes and the side walls of the great bridge: the game map draws them, and no floor lies under them"}
t["trims"]=[
 {"name":"gardens","why":"the gardens as people see them: the upper terraces, walkways and bridges, and the courts in the open between them","target":[{"source":"main"},{"source":"sub"}],
  "ops":nf+[plants,shards,{"op":"cut","above":3,"why":"gates, posts, the shrine's porch and the towers over their landings"},keep]},
 {"name":"undercourts","why":"the lower courts of the islands, where the terraces, footbridges and walkways of the gardens trim lie over them","target":[{"source":"main","h":[1.5,9.5]},{"source":"main","h":[20.5,35.5]}],
  "ops":[plants,shards,{"op":"cut","above":3,"why":"the terraces, footbridges and walkways over the lower courts"}]}]
json.dump(t,open('out/trim.json','w'),indent=1)
import re
ex=[]
for l in open('scratch/h.txt'):
    p=[x.strip() for x in l.split('|')]
    if len(p)<7 or not p[0].isdigit() or p[1]!='main' or float(p[4])<1.5: continue
    b=eval(p[2]); lo,hi=map(float,p[3].split(' to '))
    top=max(map(float,re.findall(r'-(\d+\.\d)',p[6])))
    if top>41 and lo>39: print('not excluded',l[:150]); continue
    if hi>35.3: hi=35.3
    if lo<15: hi=min(hi,9.3)
    ex.append({"source":"main","box":[round(b[0]-.3,1),round(b[1]-.3,1),round(b[2]+.3,1),round(b[3]+.3,1)],"h":[round(lo-.5,1),round(hi+.2,1)]})
print(len(ex)); t["trims"][0]["exclude"]=ex
json.dump(t,open('out/trim.json','w'),indent=1)
