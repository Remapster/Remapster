import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='west-way':
        e['applies_to']={'box':[436,1010,558,1038]}
        e['text']=("The corridor behind the west door is now closed by a wall at x 440 (ticket-2026-12-31, E-01). "
          "The decor adds nothing there on purpose: no label, no arrow and no barrier bar, as the floor does not go on behind the wall. "
          "Whether the game carries players from this door into the battle on 165/101 is the cartographer's open question for the editor. "
          "If it does, the red dashed line (E-13) comes from the zone's jumps and compose, not from the decor.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
s=s.replace("There were no remarks, no findings and no game map.","This run is for ticket-2026-12-31: the cartographer closed the corridor behind the west door with a wall at x 440. The decor and the label needed no change for it: nothing of them lies in the corridor, and a closed way gets no name or arrow. Only this report and the handoff `west-way` are new.\n\nThere were no findings, no remarks for the decorator and no game map.")
i=s.index("- Whether the west door really")
s=s[:i]+"- Whether the game carries players from the west door into the battle on 165/101. The data here shows no such jump, so none is drawn. See `west-way` in the handoff.\n"
open(p,'w').write(s)
