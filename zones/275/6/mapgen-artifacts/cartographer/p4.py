import json
p='out/replies.json'; r=json.load(open(p)); r[0]['changed']+=['wall-%d'%i for i in range(89,97) if 'wall-%d'%i not in r[0]['changed']]; json.dump(r,open(p,'w'),indent=1)
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='passage-sides']
for e in h:
    if e['id']=='great-hall-bank':
        a=e['text'].index('Not measured'); b=e['text'].index('The main floor height')
        e['text']=e['text'][:a]+'Whether people can drop down over the ledge was not measured here; F004 asks for a one-way arrow, as on 275/1 and 275/7. '+e['text'][b:]
h.append({"id":"passage-sides","for":["reviewer"],"text":"wall-89 to wall-96 are short straight pieces behind the doorways of the four passages. They end loose on purpose: compose lets them go on and fade. Without them the sides ran slanting from the doorway to the wider corridor.","applies_to":{"box":[624,736,1156,1232]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("all maps of the zone have to change.\n","all maps of the zone have to change.\n- The four passages have short straight walls behind their doorways (wall-89 to wall-96), so that their sides do not slant. Lint lists their 8 loose ends; compose fades them.\n")
s=s.replace("which decides about a one-way arrow.","not measured. The other maps of the zone show a one-way arrow there (F004).")
open(p,'w').write(s)
