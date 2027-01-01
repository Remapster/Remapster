import json,pathlib
o=pathlib.Path(__file__).resolve().parent.parent/"out"
h=[e for e in json.loads((o/"handoff.json").read_text()) if e["id"] not in("wet-hollows-left-dry","pond-shores-angular")]
for e in h:
    if e["id"]=="ponds-colour": e["text"]="Both waters in the north have the greener pond colour, as the game map tints them green. The three ponds across the ways have the same one (S-03)."
h.append({"id":"ponds-across-the-way","for":["reviewer"],"applies_to":{"box":[844,1032,1190,1118]},"text":"The ponds at (1176, 1044), (920, 1064) and (856, 1112) are meant (ticket-2026-12-31, W-12): the brief lists all three as hollows with deep water, though the 3D view and the game map show bare ground. They reach from wall to wall, and people walk on through them: no wall stands across. Their two light shores are the cartographer's wall-2 to wall-7, so the decor has only the fill."})
(o/"handoff.json").write_text(json.dumps(h,indent=2,ensure_ascii=False)+"\n")
(o/"report.md").write_text("""# Everbloom Hollow, map 86/17: decorator, round r0 (regeneration ticket)

- **ticket-2026-12-31, carried out**: the brief's table "Hollows with water" lists all three places, each as deep water: (1176, 1044) as I-8 (1164, 1041), (920, 1064) as G-8 (921, 1060), (856, 1112) as G-9 (859, 1112). Each is now filled with the pond colour, in the outline the cartographer left open. The shores across the way are the cartographer's. No wall stands across, so the ways stay open.
- **Basin in the north-west and pond in the north-east**: fill and edge redrawn along the cartographer's softer shore (F001).

Unchanged: the steps on both slopes (F002), the basin as plain water (F003), and no labels, as the game map prints no names and there are no exits to other zones.

Unsure:

- The table also lists deep water at (1191, 1054), (906, 1075) and (844, 1097), in narrow burrows beside the three ponds. The remark does not name them, the game map does not draw them and the cartographer's wall runs past them, so no water is drawn there.
- The shore of the two northern waters is softer, but still shows slight corners at high zoom. The water follows the floor's points exactly.
""")
