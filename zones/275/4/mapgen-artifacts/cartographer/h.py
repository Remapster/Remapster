import json
h=json.load(open('out/handoff.json'))
for e in h:
  if e['id']=='hall-steps':
    e['text']="The west part of the great hall goes down in low steps of about half a yalm, from 181 to 178 yalms, at about u 872 and u 886 on the middle line. East of u 912 the floor is a ramp down to 170. The sloping corridors are ramps too, without steps, as seen in the west one and in the north ring."
json.dump(h,open('out/handoff.json','w'),indent=1)
