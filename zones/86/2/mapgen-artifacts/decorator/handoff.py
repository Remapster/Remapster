import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id'] not in('hollow-no-water','decor-empty')]
h[:0]=[
{"id":"labels-empty","for":["reviewer"],"applies_to":{"sub_area":"cave"},"text":"labels.json is empty on purpose, and decor.svg has only the pond. The game map shows only the cave's rim and the pillar, both in the floorplan, and prints no name but the zone's title. The brief lists no exits and no rooms. Under T-06 nothing is invented."},
{"id":"hollow-is-pond","for":["reviewer"],"applies_to":{"box":[1096,986,1120,1016]},"text":"The hollow in the north-east is filled as a pond (ticket-2026-12-31, W-12); this replaces the earlier entry hollow-no-water. The brief lists both of its parts under Hollows with water, each as deep. The game map and the texture show no water there: that is known. The pond reaches from wall to wall across the only way to 86/3, and no wall crosses it. Its shore lines are the cartographer's, so the decor has no edge of its own. The dark hole at about (1118, 984) is not in that table and lies behind the wall, so it has no water."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
