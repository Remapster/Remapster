import json
p='out/drawing.svg'; s=open(p).read()
a='<path id="wall-tc55b0"'
assert s.count(a)==1 and 'wall-25"' not in s and 'wall-26"' not in s
s=s.replace(a,'<path id="wall-25" class="rm-s-wall_built" data-layer="walls" d="M1472,755 L1472,781"/>\n<path id="wall-26" class="rm-s-wall_built" data-layer="walls" d="M1344,1267 L1344,1293"/>\n'+a)
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='east-corridor-ends':
        e['for']=['decorator','reviewer']
        e['text']=("The corridors behind doors _0rc and _0rd are closed by a wall line at the end of their floor, wall-25 at x 1472 and wall-26 at x 1344 (F004, E-01): no exit or passage is there, and the ground breaks off with a fall of about 25 yalms. "
          "This takes back what older handoffs say about open ends and loose wall ends here. No exit label or arrow belongs there. Not known whether people can get in through the two doors.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F004","reply":"fixed","text":"One straight built wall line now closes each corridor at the end of its floor: wall-25 from (1472, 755) to (1472, 781) and wall-26 from (1344, 1267) to (1344, 1293), each sharing its end points with the two side walls. Floor, side walls and the openings at _0rc and _0rd are unchanged. The handoff east-corridor-ends says so and no longer asks the editor.","changed":["wall-25","wall-26"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; r=open(p).read()
r=r.replace("round r0 (regeneration)","round r1 (regeneration)")
r=r.replace("Nothing else in the drawing changed. There were no open findings for the cartographer.","## Findings\n- **F004**: fixed. A built wall line closes each of the two east corridors at the end of its floor (wall-25, wall-26), as E-01 asks where the ground ends with no exit or passage.\n\nNothing else in the drawing changed in this run.")
i=r.index("- The two east corridors behind"); j=r.index("- Whether people can enter those"); r=r[:i]+r[j:]
r=r.replace("Whether people can enter those corridors at all","Whether people can enter the two east corridors behind _0rc and _0rd at all")
open(p,'w').write(r)
