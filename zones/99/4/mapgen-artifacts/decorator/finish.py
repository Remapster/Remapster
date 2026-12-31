import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='trap-floor-label-kept']
for e in h:
    if e['id']=='arena-decor-kept':
        e['text']="The arena belongs to this map now (F001). Its decor was checked against the new upper and lower pictures: the fire stands in the channels, along the two bridges and on the two side platforms lie where they are drawn, so they stay. New is only the water in the two channels (channels-filled)."
    if e['id']=='terrace-stands-not-drawn':
        e['text']="The new upper picture and the 3D view show two more fire stands on the north terrace, at about (987, 669) and (997, 669), at the inner corners of the rock blocks (wall-12). The original does not draw them and the brief does not list them as new, so they are left out here too. If they are wanted, they belong on both maps."
    if e['id']=='one-way-arrow-past-the-way':
        e['id']='one-way-arrow-size'
        e['applies_to']={'box':[984,568,1000,598]}
        e['text']="The one-way arrow at the north drop, one-way-north, came into this run at half size (56 x 20) and is unchanged. It now lies whole on the drawn way. Its head is 10.5 px wide and the floor between the wall lines 9 px, so both wings touch the walls, where E-09 asks for about 2 px free. At 0.3, the smallest size L-06 allows, about 1.3 px would stay free. I left it, because this run takes back no change that came with the files; if the original's arrow is made smaller, this one should follow. F005 cites it under its old id, drop-arrow."
h.append({"id":"channels-filled","for":["reviewer","cartographer"],"applies_to":{"box":[974,779,1010,817]},"text":"Both channels are filled with rm-f-pond (pond-channel-west, pond-channel-east) on the outlines wall-t15382 and wall-2, as arena-channels asks and W-12 has it. The pictures show dark, dry ground there; the data's water counts. The original may still have them without water; its drawing is not in this folder to compare."})
json.dump(h,open(p,'w'),indent=2)
json.dump([{"id":"F006","reply":"fixed","text":"The label trap-floor is out of labels.json, as the remark no-trap-floor-name asks too. The room, the dashed corridor under it and the fire stands bowl-trap-1 and bowl-trap-2 are unchanged. The map has no labels now: it has no exits to other zones and the game map prints no names.","changed":["trap-floor"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','a').write("""
# Regeneration run for the arena, round r0

- **Remark no-trap-floor-name, finding F006**: done. The label "Trap Floor" is taken out. The room, the dashed corridor and the two fire stands stay. The map has no labels now.
- **Arena channels**: both are filled as ponds, as the data has water in them (W-12) and the cartographer asked.
- **Arena decor**: checked against the new upper and lower pictures. The fire stands lie where they are drawn; nothing was moved.
- The label and the arena points in the earlier parts of this report are settled by this.

Unsure of:

- The channels look dry in the pictures; the water rests on the data alone. Whether the original has it could not be checked.
- The one-way arrow at the north drop came at half size and was left so. Its head still touches both walls of the narrow corridor (E-09).
- Two fire stands on the north terrace, at about (987, 669) and (997, 669), are clear in the new picture but not drawn, as in the original.
""")
