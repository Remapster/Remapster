import json,sys
t=json.load(open('scratch/trim-ok.json'))
o=t['trims'][0]['ops']
H=float(sys.argv[1])
b=[248,216,264.4,232]
w="ceilings of the tower and of the way down"
new=[{"op":"cut","above":3,"box":x,"why":w+", "+n} for x,n in [([226,145,286,b[1]],"north of the pillars"),([226,b[3],286,245],"south of the pillars"),([226,b[1],b[0],b[3]],"west of the pillars"),([b[2],b[1],286,b[3]],"east of the pillars")]]
new.append({"op":"cut","h":H,"box":b,"why":"ceiling over the middle of the hall; higher here, so that the four pillars keep the moulding round them (4.0) and show from above"})
t['trims'][0]['ops']=new+o[1:]
json.dump(t,open('out/trim.json','w'),indent=1)
