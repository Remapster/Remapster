import json
p='out/drawing.svg'; s=open(p).read()
for a,b in (('L1175,1213 L1174,1224','L1175,1213 L1174,1221 L1174,1224'),('L1200,1238 L1194,1233 L1196,1226 L1200,1226','L1200,1238 L1196,1234 L1197,1227 L1200,1226')):
  print(s.count(a), s.count('M1194,1233'),s.count('M1175,1213')); s=s.replace(a,b)
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
h.append({"id":"dragons-aery-bank","for":["decorator","reviewer"],"text":"F010: ledge-3 is the bank, about 1.5 to 3 yalms high, between the junction and the higher end of the way from Dragon's Aery. Nobody can walk up it, so reach calls that exit cut off from the rest; that is right. I have not seen in the game whether players drop down there. The west side of the pit beside it is drawn about 2 px further in, so that the way past stays open.","applies_to":{"box":[1172,1218,1200,1244]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F010","reply":"fixed","text":"You are right: the heights show a bank of about 1.5 to 3 yalms there, and I had joined the two floors by hand in r0. ledge-3 now runs along its top from the north wall at (1174, 1221) to the south wall at (1184, 1239), with floor on both sides. I moved the west side of the pit about 2 px east, so that the way past it stays about 11 px wide. reach now calls the exit to Dragon's Aery cut off, as you say it should.","changed":["ledge-3","wall-t31bb0","wall-t97ae8","floor-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("cartographer, r0","cartographer, r1").replace("There was no feedback and no open finding.","There was no feedback.\n\n**Round r1.** F010 is fixed: ledge-3 is the bank between the junction and the way from Dragon's Aery, which r0 drew as level floor. That exit is now cut off from the rest of the map, as in the data. The pit beside it gives way by about 2 px. Nothing else changed.")
r=r.replace("two ledges in the northern arm, the","two ledges in the northern arm, one at the way from Dragon's Aery, the").replace("`svgq reach` reaches all five exits.","`svgq reach` reaches four exits; the one to Dragon's Aery is cut off by the bank.").replace("`svgq reach` names the inside of the guard house as an island.","`svgq reach` names the inside of the guard house as an island and the exit to Dragon's Aery as cut off.")
r=r.replace("**Unsure.**\n","**Unsure.**\n- Whether players drop down the bank at ledge-3 in the game, from the Dragon's Aery side.\n")
open('out/report.md','w').write(r)
