import json,subprocess
L=json.loads(subprocess.run(['git','show','ff7ffb4:out/labels.json'],capture_output=True,text=True).stdout)['labels']
B={l['id'].split(':')[-1]:l for l in L}
def ex(i,anchor,ang,gap,ln,off,al,va='middle',wrap=320,why='',leader=None):
    l=B[i]; l['anchor']={'map':anchor}; l['arrow']={'angle':ang,'gap':gap,'length':ln}
    l['label'].update(offset=off,align=al,valign=va,wrap=wrap)
    if leader: del l['arrow']; l['leader']=leader
    l['note']+='; '+why
ex('z376',[1439,544],0,8,84,[106,-32],'left',why='starts at the end of the drawn road, on two lines as the game map prints it')
ex('z374',[1536,992],0,8,84,[106,-10],'left',wrap=400,why='starts at the end of the drawn road; one line, so that Inner Horutoto Ruins fits below')
ex('z378',[705,1050],90,8,29,[0,68],'center',why='starts at the end of the drawn road')
ex('z37g',[826,1202],180,8,52,[-74,-15],'right',why='starts at the end of the tunnel')
ex('z370',[1272,1126],90,8,26,[50,61],'center',why='starts at the end of the tunnel')
ex('z372',[1190,1304],0,8,84,[106,0],'left',why='starts at the end of the tunnel')
ex('z37a',[782,518],270,2,56,[90,-120],'center',why='west of the stairs the coast leaves no room on the land, so the name stands north of them')
ex('z37c',[752,1360],0,0,0,[-190,164],'center',why='no land by the tower has room for the name, so it stands on the bay, with a leader to the round floor',
  leader={'points':[[-17,17],[-17,164]],'shape':'straight','start':'dot','attach':'right'})
ex('z37e',[1216,1022],0,0,0,[170,14],'left',wrap=420,why='the field west of the stairs has no room, so the name stands east of the cliff with a leader to the tower',
  leader={'points':[[148,0]],'shape':'straight','start':'dot'})
L+=json.load(open('water-names.json'))['labels']
for l in L[-2:]: l['note']='gamemap: position and line breaks from water-names.json'
L+=[{"id":"outpost","type":"building","anchor":{"map":[1022,801]},"label":{"text":"Outpost","offset":[31,-300],"align":"center","valign":"middle"},"leader":{"points":[[31,-31]],"shape":"straight","start":"dot"},"note":"gamemap: printed at (1053, 449); moved down off the grid line, the leader as the game map draws it"},
{"id":"starfall-hillock","type":"relief_name","anchor":{"map":[1152,730]},"label":{"text":"Starfall Hillock","offset":[-14,130],"align":"center","valign":"middle"},"note":"gamemap: printed at (1138, 843); one line just under the grid line that runs between the two printed ones, clear of the leader of Outpost"},
{"id":"windurst","type":"place","anchor":{"map":[1540,1165]},"label":{"text":"The Federation of\nWindurst","offset":[120,-13],"align":"center","valign":"middle"},"note":"gamemap: printed at (1540, 1165); moved east to clear the exit Windurst Waters"}]
json.dump({"units":"px","labels":L},open('out/labels.json','w'),indent=1)
