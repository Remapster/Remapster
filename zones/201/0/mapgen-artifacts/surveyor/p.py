import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='high-ledges':
        e['text']="A large rock stands against the south wall of the hall, its top at 6 to 6.4 yalm, out of reach. The cut takes its top off, so the pictures show only its foot, with a gap behind it. It is rock, no floor and no opening (F-05)."
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("Eight of its settings, tried one by one or at extreme values together, changed no line;","Five of its settings tried one by one, and eight at extreme values together, changed no line;")
s=s.replace("and three small ledges in the rock.","the top of the large rock at the south wall of the hall, and two small ledges beside the way past the exit.")
open(p,'w').write(s)
