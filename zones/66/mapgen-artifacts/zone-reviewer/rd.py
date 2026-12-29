import json,sys
a,b=int(sys.argv[1]),int(sys.argv[2])
d=json.load(open('findings.json'))
if a==0: print(d['findings'][0].keys())
for f in d['findings'][a:b]:
    print('#',f['id'],f['map'],f['severity'],f['role'],f['title'][:60])
    for k,v in f.items():
        if k in('said','replies','history','on_the_map','thread','log'): print('   ',k,json.dumps(v,ensure_ascii=False)[:1300])
