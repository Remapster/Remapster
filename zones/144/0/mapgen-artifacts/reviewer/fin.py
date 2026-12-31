import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows one cave hall with its way in from Palborough Mines: a closed rock rim, a plank fence inside it, four free rocks and the round disc in the middle. Walls, fence, rocks and disc lie where the texture and height maps have them, the exit is open and named, and all checks are clear. No finding."
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']),d['new'])
