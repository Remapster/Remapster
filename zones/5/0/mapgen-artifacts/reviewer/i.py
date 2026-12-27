import json,os
if not os.path.exists('out/review-delta.json'):
    json.dump({"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]},open('out/review-delta.json','w'))
