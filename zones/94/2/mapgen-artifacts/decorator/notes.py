import json
p='out/report.md'; s=open(p,encoding='utf-8').read()
i=s.index('Two remarks were new'); j=s.index('## Drawn in earlier runs')
s=s[:i]+"""Nothing had to be drawn this time: decor.svg and labels.json are as the last run left them. All four remarks were followed in earlier runs, and no findings were open for this role. New since then is the river's open south end, a change of the cartographer. I looked at the finished map beside the game map, at both ends of the river and at both gates.

## Changed on master
- The south end of the Blacktea River has no line across any more (remark blacktea-south-end-open, finding F007). The water needed no change: it fades out between the two banks there, as at the north end, with no hard edge.

## Remarks
- pond-green-water: kept. The pond and the Blacktea River have the greener pond colour.
- river-name-on-water: kept. Blacktea River lies on the river, on one line, turned to read downwards, at the place the remark gives.
- west-gate-one-way: kept. The red arrow runs out through the west gate, from the road to the street.
- south-gate-one-way: kept. The red arrow runs north through the south gate, from the road to the street.

"""+s[j:]
a='both in the pond colour since this run.'; assert s.count(a)==1
s=s.replace(a,'both in the pond colour.')
a='## Unsure\n'; assert s.count(a)==1
s=s.replace(a,a+"- The shaft of the west gate's arrow passes close to the southern wall end, as the opening is only about 10 px wide. An earlier review accepted it, so it stays.\n- decor-check lists nine spots: the gate towers over the wall ends and the garden beds along their walls. Both are meant, and earlier reviews accepted them.\n")
open(p,'w',encoding='utf-8').write(s)
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
h.append({"id":"river-south-end","for":["reviewer"],"applies_to":{"box":[1540,690,1632,764]},
"text":"The south end of the Blacktea River is open since the cartographer's change (blacktea-south-end-open, F007). The preview shows the water fading out between the banks, as at the north end. water.blacktea-river has no line of its own, so its shape stays as it was."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
