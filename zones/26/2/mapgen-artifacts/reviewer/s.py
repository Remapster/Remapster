import json,re
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is open and readable on every route, all names are at the right place, and the four exit roads have their changed floors with solid, fading sides. What the ticket asks for is missing at one place: the open shaft round Breakaway Bridge is bare paper and should be a brown pit (W-12). N-02 has nothing to name here."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),len(d['new']),d['changes'][0]['status'],re.findall(r'\bart\b',json.dumps(d)))
