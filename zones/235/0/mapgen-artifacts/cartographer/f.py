import json,sys
d=json.load(open('findings.json'))
fs=d.get('findings',d) if isinstance(d,dict) else d
a,b=int(sys.argv[1]),int(sys.argv[2])
for f in fs[a:b]:
    print(f['id'],f.get('cell'),f.get('box'),f.get('role'),f.get('status'),f.get('text','')[:1000]);print()
print(len(fs))
