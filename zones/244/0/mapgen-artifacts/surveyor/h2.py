import json
p="out/handoff.json";d=json.load(open(p))
d[1]["text"]="In the wall lines of 'street', the lines on the open street at about (212..236, 203..222) are the walls of the stables room below, not walls of the street. The street's edge over the yard is a real drop of 8 yalms. The street juts out over the yard on pillars there by about 2 yalms or more, on the north and west (piece P4 of the brief): that strip is street, no bridge, and the yard runs on under it to the wall, which 'stables' shows. The yard's east wall has its line only in 'stables'."
json.dump(d,open(p,"w"),indent=1)
r=open("out/report.md").read()
r=r.replace("the pieces on level 1 are small tops and the edge round the stables yard. `P4` in the brief is that edge, not a bridge.","the pieces on level 1 are small tops and the edge of the street, which juts out over the stables yard on pillars. `P4` in the brief is that edge, not a bridge.")
open("out/report.md","w").write(r)
