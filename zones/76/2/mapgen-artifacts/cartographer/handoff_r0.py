import json
p='out/handoff.json'
d=json.load(open(p))
for e in d:
    if e['id'] in('apse-drop-west','apse-drop-east'):
        w,l=('wall-16','ledge-1') if e['id'].endswith('west') else ('wall-20','ledge-2')
        e['text']=(f"Nobody gets to the round south end, about 4.5 yalms under the hall and its half-round balcony: stops.geojson has an unseen wall along the whole balcony edge, both ways. So its outer wall {w} is pale (data-unreached, F-03), as ticket-2026-12-31 asks. {l} and the walls of the hall keep full strength, and the floor stays. No red arrow and no stairs here. The game map shows no line at the drop; it is real in the height data (W-05).")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
