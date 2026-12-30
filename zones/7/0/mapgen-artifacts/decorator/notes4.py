import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='tor-hook']
for e in h:
    if e['id']=='ways-darker-fill': e['text']=e['text'].replace("In this run they were made again only round the Tor and round the rock at (638,1025), where the floorplan changed.","In this run they were made again only where the floorplan changed: round the Tor, round the rock at (638,1025) and at the plain's edge near (765,971).")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); print(len(h),[e['id'] for e in h])
r=open('out/report.md').read()
r=r.replace("# Decorator, map 7/0 Attohwa Chasm, r0\n\nNo findings were open.","""# Decorator, map 7/0 Attohwa Chasm, r1

## Round r1

No findings were open for me. The floorplan had changed at two places, and my work follows it there:

- **The rock at the Tor's north-west corner**, near (1262,1025): its cliff line, rock colour and the dark ground round it are drawn anew. The stray curl is gone.
- **The plain's edge near (765,971):** the dark ground follows the new wall.

Everything else is as it was after r0.

## Round r0

No findings were open.""")
r="\n".join(l for l in r.split("\n") if not l.startswith("- A small hook of rock"))
r=r.replace("## Changed in this run","### Changed").replace("## The other remarks","### The other remarks")
open('out/report.md','w').write(r)
