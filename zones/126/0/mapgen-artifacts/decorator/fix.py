import re,json,pathlib
p=pathlib.Path('scratch/build.py');s=p.read_text()
s=s.replace("w=P('wall-t37dae',True); S2+=w[:w.index((967,1079))+1]","w=P('wall-t37dae',True); S2+=w[w.index((1100,1079)):w.index((967,1079))+1]")
s=re.sub(r"\nS=P\('wall-11'.*?\nS2=","\nS2=",s,flags=re.S)
s=re.sub(r"\(690,751\),\(695,740\).*?\(756,727\)","(690,751),(694,742),(697,732),(698,724),(702,717),(703,711),(701,706),(705,693),(709,705),(713,707),(717,697),(721,705),(725,704),(729,688),(733,704),(737,705),(741,697),(745,707),(749,705),(753,693),(757,706),(755,711),(755,717),(756,727)",s)
a=s.index(" [(712,668)");b=s.index(" [(718,783)")
s=s[:a]+""" [(711,712),(712,722),(706,730)],[(747,712),(746,722),(752,730)],
 [(724,711),(725,726),(729,732),(733,726),(734,711)],
 [(715,746),(717,740),(722,737)],[(743,746),(741,740),(736,737)],
"""+s[b:]
p.write_text(s)
q=pathlib.Path('out/labels.json');j=json.loads(q.read_text());L={l['id']:l for l in j['labels']}
l=L['exit.zone_line:z3i2'];l['arrow'].update(gap=52,length=76);l['label'].update(offset=[-68,-144],align='center',wrap=260)
l['note']+='; wrapped and set above its arrow: west of the arrow is sea'
l=L['exit.zone_line:z3i4'];l['arrow'].update(gap=30,length=60);l['label'].update(offset=[-140,92],align='center',wrap=260)
l['note']+='; the road ends in the tower, so the arrow lies on it and the label stands at its foot'
l=L['exit.zone_line:z3i0'];l['arrow'].update(gap=46,length=80);l['label'].update(offset=[0,138])
j['labels']=[x for x in j['labels'] if x['id'].startswith('exit')]+[
{"id":"place.delkfutts-tower","type":"building","anchor":{"map":[729,700]},"label":{"text":"Delkfutt's Tower","offset":[-150,-94],"align":"center","valign":"middle"},"note":"gamemap: printed at (572, 640); on one line and higher, because the second line would lie on the cave"},
{"id":"water.sea-of-shumeyo","type":"water_name","anchor":{"map":[1380,384]},"label":{"text":"Sea of Shumeyo","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1380, 384)"}]
q.write_text(json.dumps(j,indent=2))
