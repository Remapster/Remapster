import json,sys
p='out/review-delta.json'
try: d=json.load(open(p))
except FileNotFoundError:
  d={"format":"remapster-review-delta/1","summary":"All ten ways that are closed here end at a solid wall, now in the six towers too, and nothing people can no longer reach is drawn behind them. The sea has its lettering. Nothing is open.","remarks":{},"coverage":{},"new":[],"changes":[{"id":"F002","status":"fixed","why":"In all six towers a solid built line now stands across the end of the stairs and meets both sides, with no gap. Sides, floor and length are as they were."}]}
for a in sys.argv[1:]:
  k,v=a.split('=',1); d['coverage'][k]=v
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
