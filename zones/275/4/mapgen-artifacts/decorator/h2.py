import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='platform':
        e['id']='platform-out'
        e['text']="The stepped platform in the west hall has no mark, on purpose (F007, W-05): its top is only about 1.4 yalms over the hall's floor and the game map draws nothing there. People walk over it."
    if e['id']=='terrace-drops':
        e['id']='terrace-no-arrows'
        e['for']=["reviewer"]
        e['text']="The two terrace edges have no red arrows, on purpose (F006, E-09): the floor between the pillars is a ramp in the same hall, from 178.1 yalms at u 915 to 170.4 at u 960 along v 988, and leads back up."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
 {"id":"F006","reply":"fixed","text":"drop-north and drop-south are gone, with nothing in their place. I measured the ramp between the pillars: it falls evenly from 178.1 yalms at u 915 to 170.4 at u 960 along v 988, so there is a way back up in the same hall (E-09). The ledge lines are the cartographer's and stay.","changed":["drop-north","drop-south"]},
 {"id":"F007","reply":"fixed","text":"platform-top is gone, so the west hall is plain floor. I measured the hall's floor at about 190.3 yalms and the platform's top at 191.5, and the game map draws nothing there.","changed":["platform-top"]}
],open('out/replies.json','w'),indent=2)
