import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='sunken-part':
        e['text']=("The south-west part of the north-east hall lies 10 yalm lower. Since the remark corner-ledge-on-the-drop, ledge-t92829 runs along the foot of the steep bank, where the last 3 yalm drop straight: (1046,797) to (1118,797) to (1118,870). The bank above it, up to about 8 px wide, has no line of its own on purpose. The game map does not show the drop. The four pointed shapes on the bank are left out as detail. The lower part is reached by the south-west corridor. The red arrow at (1126,830) stays where it is, as the remark says; the line it crosses is now at x 1118.")
h.append({"id":"bank-tone","for":["reviewer"],"applies_to":{"box":[1117,808,1126,858]},"text":"In the preview, compose's shading leaves small ragged patches of darker tone, up to 4 px wide, just east of ledge-t92829 at about y 812 to 824 and 842 to 855, beside the pointed shapes of the bank. They come from the shading, not from the drawing; the line stays where the remark corner-ledge-on-the-drop puts it."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a=s.index('# '); b=s.index('## Done')
s='''# Cartographer, map 275/3, round r0 (regeneration ticket)

## This round
- corner-ledge-on-the-drop, done: ledge-t92829 now runs from the west wall at (1046,797) to (1118,797) and down to the south wall at (1118,870), on the sheer 3 yalm drop at the foot of the bank. Both ends meet the walls. The height map shows the drop there, within 1 px.
- The arrow is the decorator's and was not touched. By its place at (1126,830) it should still cross the line; the preview here does not show it.
- Nothing else in the drawing changed.

'''+s[b:]
s=s.replace("- The bank of the sunken part is steep, then drops 3 yalm. It has one line, along its top; the line was moved there from the traced foot. People may be able to drop down it.",
"- The bank of the sunken part is steep, then drops 3 yalm. It has one line, on that drop at its foot.\n- compose's shading leaves small ragged patches of tone just east of the moved line, near (1120,818) and (1120,848).")
open(p,'w').write(s)
