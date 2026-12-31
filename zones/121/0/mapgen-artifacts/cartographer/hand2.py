import json
P='out/handoff.json'; h=json.load(open(P)); D={e['id']:e for e in h}
e=D['crystal-pits']; e['id']='crystal-ponds'
e['text']=("hollows-with-water: the four round hollows are ponds and no pits: wall-4 (E-8, (652, 1039)), wall-5 (G-8, (910, 1037)), wall-6 (G-10, (908, 1262)) and wall-7 (I-10, (1201, 1232)). "
"The floor data has deep water at the bottom of each. Each is a closed wall line with no mark and no floor inside, so compose fills nothing there. Decorator: please fill each with the pond colour, rm-f-pond (S-03), right up to its line and not past it, and add no second outline; lines pit-1 to pit-4, if they are still in the decorations, go. Keep the way past each clear. "
"This takes back the older handoffs crystal-pits (brown fill) and deep-pits (no water there).")
e=D['pit-1']; e['id']='pond-1'
e['text']="The eastern part of the hollow in E-8, under the fallen trunk, is floor on purpose, as the way runs over the trunk there. So the pond wall-4 is smaller than the hollow in the pictures. Put no water on the floor outside the line. This replaces the older handoff pit-1."
e=D['small-pools']; e['for']=['decorator','reviewer','editor']
e['text']="The three small pools at (714, 975), (882, 1163) and (1007, 1355) lie in narrow ways that run through. The brief's table of hollows with water lists them too, with deep water about 1.1 to 1.2 yalms under the ground, but hollows-with-water does not name them. I left them as floor: each pool fills its way from side to side, so an edge round it would make the way look shut, and water under the floor would be hidden. Question for the editor: is plain floor right there, or should the water show?"
e=D['trunk-rings']; e['text']=e['text'].replace('no pits, so they have no fill','neither pits nor ponds, so they have no fill')
e=D['dragons-aery-bank']; e['text']=e['text'].replace('west side of the pit beside it','west side of the pond beside it (wall-7)')
json.dump(h,open(P,'w'),indent=2,ensure_ascii=False); open(P,'a').write('\n')
