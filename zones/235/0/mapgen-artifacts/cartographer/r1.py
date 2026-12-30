import json
json.dump([{"id":"F056","reply":"fixed","text":"You are right: the floor runs level at 12.0 yalms onto the landing and the steps go down evenly from there. ledge-5 is out, so the stairs are open at the head between (915,1022) and the wall at x 928. ledge-t9b860, the wall at x 928 and the floor are unchanged. I checked the other lines I had across or beside flights at (1043-1069,563), (1107-1133,1062), (1107-1133,1140) and (1313-1338,1280): each runs along the side of its flight, at a drop, and stays.","changed":["ledge-5"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("# Bastok Markets 235/0, cartographer, round r0 (regeneration ticket)","# Bastok Markets 235/0, cartographer, round r1 (regeneration ticket)")
a="## Finding\n"; assert s.count(a)==1
s=s.replace(a,"## Findings\n- F056 (r1): fixed. ledge-5 closed the head of the sunken stairs from Firewater Circle to the street by the Goldsmiths' Guild. It was my mistake, from the run of 2026-12-23: no drop stands there. The line is out and the way is open.\n")
s=s.replace("- F053: fixed.","- F053 (r0): fixed.")
open(p,'w').write(s)
