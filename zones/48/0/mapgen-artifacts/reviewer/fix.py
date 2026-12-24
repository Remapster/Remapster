import json
p='out/review-delta.json'; d=json.load(open(p))
f=[x for x in d['new'] if x['role']=='compose'][0]
f.update(category='wrong',title="the shadow in the Hall of Binding lies on the walkway, not below it",
 text="The walkway in the Hall of Binding (wall-tf0930) lies at about -3 yalm, the hall's floor 5 yalm or more below it (height map at 1490,703 and 1500,690). The soft shadow belongs on the lower ground, along the foot (H-06). Here the hall's floor has none, and a faint one lies on the walkway itself, from about x 1475 to 1520. Right would be a plain walkway and the shadow on the hall's floor along both of its sides and its end. The entry rooms, the walkway and the hall share one floor piece, floor-27, which may be why. Also in: L-5.")
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("- Whether the missing shadow in the hall is meant: compose may leave it out in one floor piece on purpose.","- Why the shadow in the hall lies on the walkway instead of the floor below it: one floor piece for both levels is a guess.")
i=s.index("- The four stalls"); s=s[:i]
s=s.replace("## Unsure of","- shops: the four stalls of Ulthalam Parade have a sword, a shirt, a rune and a pouch on their signs in the 3D view, so their labels are at the right stalls.\n\n## Unsure of")
open(p,'w').write(s)
