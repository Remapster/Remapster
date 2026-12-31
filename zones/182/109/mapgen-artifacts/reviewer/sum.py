import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The arena is complete and reads at once: terrace, two round wings, two long stairs, two south halls and three broken ends, all closed by one rim without gaps. Walls stand on the parapet, trees and pillars on their true places. No finding."
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']),d['new'],d['remarks'],d['changes'])
