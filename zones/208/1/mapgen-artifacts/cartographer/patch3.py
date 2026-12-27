import pathlib
d = pathlib.Path(__file__).parent
p = d / "gen.py"; s = p.read_text()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
rep('led_c = P("1166,910 1166,896', 'led_h = P("1139,903 1143,898 1153,897 1159,902 1166,903")  # F001\nled_c = P("1166,910 1166,903 1166,896')
rep('move(P("1139,903 1139,910 1166,910")), move(led_c)[1:]', 'move(led_h), move(led_c)[2:]')
rep('("ledge-3", N, led_f)]', '("ledge-3", N, led_f), ("ledge-7", N, led_h)]')
rep('("ledge-6", N, sh(led_f)),', '("ledge-6", N, sh(led_f)), ("ledge-8", N, sh(led_h)),')
rep('    if a in ctx:', '''    if a in ("great-hall", "square-hall"):  # F001, ids apart so that the others keep theirs
        pts = led_h + P("1166,910 1139,910")
        i, pts = ("floor-27", pts) if a == "great-hall" else ("floor-28", sh(pts))
        out.append(f'<path id="{i}" class="{FB}" data-layer="floor-L0" d="{ring(pts + pts[:1])}"/>')
    if a in ctx:''')
p.write_text(s)
p = d / "notes.py"; s = p.read_text()
rep("The three small light pieces at the south end of the great hall are tops of broken slabs, about 3 to 7 yalm", "The four small light pieces at the south end of the great hall are tops of broken slabs, about 3 to 7 yalm")
rep("[1160, 860, 1300, 916]", "[1136, 860, 1300, 916]"); rep("[648, 1244, 788, 1300]", "[624, 1244, 788, 1300]")
rep("three tops of broken slabs", "four tops of broken slabs")
rep("round r0", "round r1")
rep("There were no remarks and no findings. The whole", """## This round

- F001, fixed: the broken slab in the south-west corner of the great hall and of the square hall now has its ledge (ledge-7, ledge-8) and laid floor (floor-27, floor-28). The ledge joins that of the next slab, since the notch of rubble between them is under 2 yalms wide. The way from the tunnel into each hall stays open.

## The map

There are no remarks. The whole""")
s += '''(root / "replies.json").write_text(json.dumps([{"id": "F001", "reply": "fixed", "text": "Right, the heights show it in both halls. Each corner slab now has a ledge along its north edge and laid floor behind it, the same shape in both. Unlike your sketch, the ledge does not turn down to the south wall at x 1160 but joins the ledge of the next slab at (1166, 903), and at (654, 1287) in the square hall: the rubble between the two slabs rises too, and a notch there would be under 2 yalms wide (W-07). The way north of the slab stays open.", "changed": ["ledge-7", "ledge-8", "floor-27", "floor-28", "floor-11", "floor-17", "ledge-t920e5", "ledge-t9f824"]}], indent=1) + "\\n")
'''
p.write_text(s)
