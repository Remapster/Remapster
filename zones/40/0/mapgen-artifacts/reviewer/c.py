import json,os,sys
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"The map reads well and follows its original. The way at I-9 now ends with a wall along the fence at y 1104, with nothing drawn behind it. No new finding.","remarks":{},"coverage":{},"new":[],"changes":[{"id":"F003","status":"fixed","why":"wall-tb7e8e runs along the fence at y 1104 to (1162,1105) and meets wall-te83aa there; floor and walls south of it are gone, with nothing paler left."}]}
for a in sys.argv[1:]:
  k,v=a.split('=',1); d['coverage'][k]=v
json.dump(d,open(p,'w'),indent=1)
