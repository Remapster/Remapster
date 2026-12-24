import json
for f in json.load(open('scratch/o.json'))['floors']:
    print('FLOOR',f['n'],f['h_min'],f['h_max'],f['area_yalm2'],f['box'])
    for r in f['rings']: print(r['kind'],' '.join('%d,%d'%tuple(map(round,x['from'])) for x in r['runs']))
