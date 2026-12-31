import json
h={e['id']:e for e in json.loads(__import__('subprocess').check_output(['git','show','d0a8dca:out/handoff.json']))}
h.pop('ledge-drops'); h.pop('closed-inlets')
R=['reviewer']
h['no-names'].update(id='two-names',text="Two labels only. Ilrusi Atoll is by remark ilrusi-atoll-name. Aht Urhgan Whitegate stands beside the Runic Portal at (920,532), small and pale with no arrow, by N-02; its place in the brief is set by hand, not exact. The game map prints no name but the title, there are no zone lines to other zones, and passages to other maps of the zone carry no label (E-04).")
h['outer-coast']['text']=h['outer-coast']['text'].replace('coast.east, coast.south-east)','coast.east, coast.east-south, coast.south-east, coast.south-west-2)')
h['open-inlets']={'id':'open-inlets','for':R,'applies_to':{'box':[1530,1235,1590,1305]},'text':"The east inlet is open by remark east-inlet-open: the banks end at (1562,1262) and (1565,1281). The water and both banks fade together toward the gap; that fade is compose's. The water is drawn only to x 1578, as a longer strip left a smudge on the paper."}
h['south-west-inlet']={'id':'south-west-inlet','for':R,'applies_to':{'box':[490,1490,540,1540]},'text':"No remark asks for this one: the inlet at (513,1520) is opened in the same way as the east one, because the game map lets it fade out between two banks and S-05 asks for that."}
h['south-east-inlet']={'id':'south-east-inlet','for':R,'applies_to':{'box':[1300,1500,1370,1575]},'text':"The game map lets the water at (1350,1530) fade out to the south. Here it stays closed: the data shows a bay with reef to its south, which is drawn."}
h['no-drops']={'id':'no-drops','for':R,'applies_to':{'box':[840,1220,950,1340]},'text':"No red arrows at the high ledges by the footbridge, by remark no-drop-banks: nobody can drop there in the game. The drop the brief lists at (929,1338) has none either: stops.geojson has unseen walls there that stop people both ways."}
json.dump(list(h.values()),open('out/handoff.json','w'),indent=2)
