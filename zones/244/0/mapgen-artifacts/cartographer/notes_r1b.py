import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='shop-447-strip']
h.append({"id":"shop-447-strip","for":["decorator","reviewer"],"applies_to":{"box":[894,734,1002,832]},
"text":"The other large piece the brief lists as out of reach (196 square yalms): the strip round the north, east and south sides of shop 447, behind low parapets. It is drawn as plain floor with its outer wall at full strength, and the parapets have no line. It leads nowhere. The game map gives it no bright floor. Left as in the last run, as no finding names it; the reviewer decides whether it should be closed off like the east alley (F008)."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; r=open(p).read()
r=r.replace("finished drawing. \n","finished drawing.\n").replace("\n## Round r0\n","- Looked at, not changed: the strip nobody reaches round shop 447, behind low parapets. It is still plain floor with a full wall; the handoff asks the reviewer.\n\n## Round r0\n",1)
open(p,'w').write(r)
