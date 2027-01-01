import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='apse-out-of-reach']
for e in h:
    if e['id'].startswith('apse-no-arrow'):
        w='wall-16' if e['id'].endswith('west') else 'wall-20'
        e['text']+=f" Nobody gets there, so its outer wall {w} is pale, as ticket-2026-12-31 asks; the same remark wants no red arrow."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
