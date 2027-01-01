import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and clean, and nothing of the last map is gone. The cartographer checked ticket-2026-12-31 and left ledge-tda9db pale. That is right by F-03, as nobody gets onto the ring or the low floor round it, and the lines beside the walkway already have full strength. No new findings."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['coverage'].update({
"H-7":"The curved end keeps its floor, and wall-3 and ledge-tda9db stay pale: the ring (5.95 yalms) and the low floor (-0.5) are both out of reach (F-03).",
"H-8":"The pit's rim (wall-4) and both sides of the walkway have full strength; the pale ring joins them without a gap. Both platforms and the hall are clean. _23x is a trap door in the floor and needs no opening. The drops listed are the shaft, drawn as a pit, and the 1 yalm platforms.",
"I-9":"East chamber, its opening and the passage are clean; the name stands once, clear of the wall."})
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
