import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is easy to read: all six exits are open and named, the walls join, and the lake, rivers, roads and names of the game map are there. One piece of walkable ground is missing: the terrace on the west side at F-8. The ways past two exits also have a faint side line across their open end."
json.dump(d,open(p,'w'),indent=1)
need=[c.strip(' .') for c in open('START.md').read().split('(61):')[1].split('`')[0].split(',')]
print(len(d['coverage']),[c for c in need if c not in d['coverage']],[(n['severity'],n['cell'],n['title']) for n in d['new']])
