import json
json.dump([{"id":"F002","reply":"fixed","text":"water.river now runs to y 1220, 36 px past y 1184, over its whole width. Its lower edge is level and its east side follows the cartographer's longer shore, wall-4. compose still fades the last 65 px or so: in the preview the water is full to about y 1155, about half as strong at y 1184, and gone near y 1215, where both shores end. It goes no farther, because there is no shore drawn past that.","changed":["water.river"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='river-ends-fade':
        e['text']="The river fades out at both ends, as on the game map, with no line across. In the south it runs to y 1220, level with the end of the shores; past y 1184 there is no measured water on this map. compose starts the fade at about y 1155."
json.dump(h,open('out/handoff.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("decorator, r0\n\nThere were no remarks and no findings.","decorator, r1\n\nThere were no remarks. One finding, F002, is answered: the river now runs 36 px past y 1184 over its whole width, along the longer east shore. compose still fades it over the last 65 px or so.")
i=s.index("- **South end of the river**")
s=s[:i]+"- **South end of the river**: past y 1184 the water is not measured on this map. It follows the drawn shores to y 1220, and is about half as strong at y 1184. I have not seen the drawing of map 2/1 beside it.\n"
open(p,'w').write(s)
