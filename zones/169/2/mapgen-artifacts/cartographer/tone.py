import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id'].startswith('channel-end-'): e['text']+=" On the preview compose gives it the plain tone, lighter than the channel beside it, though it lies deeper; the drawing does not set this."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s+="- The five deep channel ends show the plain tone on the preview, lighter than the channel beside them, though they lie 2 yalms deeper. compose sets that tone, likely because each is under 40 square yalms. It could be read as a raised block.\n"
open(p,'w').write(s)
