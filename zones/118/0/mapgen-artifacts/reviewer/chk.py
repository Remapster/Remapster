import json,re,math
fb=json.load(open('cartographer.feedback.json'))['remarks']
s=open('drawing.svg').read()
for i in ['wall-6','ledge-t0541c','ledge-tf4a77','ledge-t7b5a6','wall-10','wall-64','wall-57','wall-65','wall-t75e73','wall-t75e73.1','wall-t0a180','wall-t47443','wall-tb4765','wall-tf6538','wall-tf6538.1','wall-7','wall-8','wall-9','wall-11','wall-12','ledge-td6f0b','ledge-t2136c','ledge-t83849']:
    m=re.search(r'<[^>]*\bid="%s"[^>]*>'%re.escape(i),s)
    print(i,m.group(0)[:900] if m else None)
for r in fb: print(r['id'],r['text'].split('. ')[0][:900])
