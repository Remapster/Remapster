import json
L=json.load(open('labels.json')) if json.load(open('labels.json')).get('labels') else json.load(open('out/labels.json'))
ex=[l for l in L['labels'] if l['type']=='exit']
def b(id,t,room,a,off,al,pts,note,ty='building',**k):
    d={"id":id,"type":ty}
    if room:d["room"]=room
    d["anchor"]={"map":a};d["label"]={"text":t,"offset":off,"align":al,"valign":"middle"}
    if pts is not None:d["leader"]={"points":pts,"shape":"straight","start":"dot"}
    d["note"]=note;d.update(k);return d
for l,o,w in zip(ex,([-110,90],[84,80]),(240,320)):
    l["arrow"]["gap"]=30;l["label"]["offset"]=o;l["label"]["wrap"]=w
N=[b("building.agency","Air Travel Agency",364,[988,758],[-176,-150],"right",[[-150,-150]],"gamemap: printed at (644, 609)"),
b("building.pub","Rusty Anchor Pub",365,[874,940],[-176,-140],"right",[[-140,-140]],"gamemap: printed at (528, 800)"),
b("room.cargo-a","Cargo Room A",367,[1114,1154],[-415,-128],"right",[[-154,-128]],"gamemap: printed at (559, 1039)"),
b("room.cargo-b","Cargo Room B",368,[1056,1160],[-373,-94],"right",[[-94,-94]],"gamemap: printed at (557, 1091); moved up 25 px, the grid line y 1088 runs through it there"),
b("building.magicmart","Regine's Magicmart",366,[1310,1080],[176,-148],"left",[[148,-148]],"gamemap: printed at (1669, 932)"),
b("building.auction","North Auction House",None,[1069,1322],[0,182],"center",[],"gamemap: printed at (1070, 1504)"),
b("place.docks","Airship Docks",None,[1200,640],[74,-32],"left",None,"gamemap: printed at (1294, 604); moved east, off the water",ty="place")]
json.dump({"units":"px","labels":ex+N},open('out/labels.json','w'),indent=1)
