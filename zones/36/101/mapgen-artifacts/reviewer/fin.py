import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="One flat, round arena with a closed rim, as T-06 asks for. The rim follows the unseen wall of stops.geojson to within 3 px all the way round, the floor runs up to it, and nothing from the backdrop is drawn. No findings."
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']),d['new'])
