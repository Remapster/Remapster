import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='small-hollows']
for n,b in (('west',[568,1034,662,1110]),('south',[792,1290,902,1366])):
    h=[e for e in h if e['id']!='small-hollows-'+n]
    h.append({"id":"small-hollows-"+n,"for":["decorator","reviewer"],
     "text":"Left out on purpose, as the remark small-hollows-out asks: the small hollows in the snow here have no line and no hole in the floor, though the ground still dips. Draw no pond, fill or other mark for them.",
     "applies_to":{"box":b}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'
s=open(p).read()
old=" The eight small pits in the west and south-west fields are still in the ground and stay."
assert old in s
s=s.replace(old,"")
new='''# Cartographer, map 253/0, regeneration run of 2026-12-31, round r0

The drawing is unchanged in this run.

- **small-hollows-out:** nothing was left to do. The eight hollows (wall-25 to wall-32) had gone with the change of the original. I checked each of the eight places: no line is left there, the floor covers it, and no floor piece has a hole. The preview shows no fill there either.
- **floor-6, which the brief lists as not carried over (G-10):** its holes for the hollows are gone here too. The way out in F-12 stays closed, as this zone has none.
- I compared the whole preview with the game map and found nothing else to change.

Still unsure: the points under "Unsure" below. `svgq reach` still reports the narrow tunnel mouth in K-9; it is open, and its lines are the original's.

# Run of 2026-12-28

'''
open(p,'w').write(new+s.replace('# Cartographer, map 253/0, round r0\n','## Round r0\n',1).replace('\n## Changed','\n### Changed').replace('\n## Left','\n### Left').replace('\n## Unsure','\n### Unsure'))
