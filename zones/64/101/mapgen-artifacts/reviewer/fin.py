import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads clearly: one tunnel leads through a door frame and the bridge hall into the arena, and on over the north ramp to the platform with the exit to Mount Zhayolm. Lines, posts, towers and gong stand where the heights and the texture have them, and no fault was found. Open are only the questions the roles already put to the editors: the tunnel's closed end, the gates and the low ways."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),d['new'])
