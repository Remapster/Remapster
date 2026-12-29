import json
L=json.load(open('out/labels.json'))
ex=[l for l in L['labels'] if l['type']=='exit']
def lab(i,t,text,x,y,note):
    return {"id":i,"type":t,"anchor":{"map":[x,y]},"label":{"text":text,"offset":[0,0],"align":"center","valign":"middle"},"note":note}
ex+= [lab('sharug-isle','region','Sharug\nIsle',692,512,'gamemap: printed at (686, 456); moved down so that no grid line runs through it'),
 lab('dvucca-isle','region','Dvucca Isle',1150,896,'gamemap: printed at (1199, 888); moved west, clear of the inlet'),
 lab('azouph-isle','region','Azouph\nIsle',1856,1408,'gamemap: printed at (1856, 1405)'),
 lab('arrapago-islands','sea','The\nArrapago\nIslands',1080,352,'gamemap: printed at (1457, 390); there it runs across the islands, so it stands at the west end of the printed name, on open water')]
L['labels']=ex
json.dump(L,open('out/labels.json','w'),indent=2)
