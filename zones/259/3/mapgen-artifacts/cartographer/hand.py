import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
e=[x for x in h if x['id']=='north-chamber-drawn'][0]
e['applies_to']['box']=[704,832,936,970]
e['text']=("The chamber north of the walk and its corridor are floor of this map (F002), and the new floor data agrees with their outline to about 1 px. The canal runs round the chamber, between its floor and the outer wall (712, 840) to (824, 952), and passes under the corridor from x 801 to 824; it joins the canal of the walk through the neck at y 952 to 968. "
"The small step of the canal wall at the corridor mouth, 4 to 5 px at y 880 to 912, is left out (W-07).")
h.append({"applies_to":{"box":[920,880,1008,912]},"for":["decorator","reviewer"],"id":"north-stairs-closed","meant":True,
"text":"The corridor east of the north chamber ends at a wall at x 928, y 887 to 905, the foot of the stairs, as north-stairs-shut asks: nobody can go up them. Floor, walls and the fading piece east of it are gone. This replaces what F004 asked for, the open end. Decorator: take out the stairs drawn east of x 928, and set no name and no arrow there. The game map draws the stairs as a small closed box from x 928 to 960, and the texture shows their lowest steps to x 946; both are left out on purpose."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
