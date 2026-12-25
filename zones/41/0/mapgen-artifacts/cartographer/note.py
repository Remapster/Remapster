import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"main-floor-20","for":["decorator","reviewer"],"text":"The main floor of the height tone is set to 20 yalms by hand: the snow field, the middle height of the drawn floor. mg's own value, -6.5, came from the three far ends only, since the data counts the field as not reached. The low south-east cave has the plain colour as well."})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
t=t.replace("**Left as it was.**","**Height tone.** The main floor is set to 20 yalms, the snow field. mg's own value, -6.5, came from the three far ends only and gave the field a lighter tone.\n\n**Left as it was.**")
t=t.replace("**Unsure**\n\n","**Unsure**\n\n- The deep south-east cave, about 40 yalms below the field, now has the same plain tone as the field. In the first preview, before the ways were closed, it was darker.\n")
open(p,'w').write(t)
