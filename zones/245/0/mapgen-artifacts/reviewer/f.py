import json
for f in json.load(open('findings.json'))['findings']:
    print(f['id'],f['role'],f['cell'],f['severity'],f['status'],'loop',f['loop'],'|',f['title'])
    for k in ('replies','history','notes','decision','editor','thread','said'):
        if f.get(k): print('   ',k,json.dumps(f[k])[-700:])
print(json.load(open('findings.json'))['findings'][-1])
for r in ('surveyor','cartographer','decorator'):
    for m in json.load(open(r+'.feedback.json'))['remarks']: print(r,m['id'],m.get('kind'),m['text'],'WHY',m.get('why'))
