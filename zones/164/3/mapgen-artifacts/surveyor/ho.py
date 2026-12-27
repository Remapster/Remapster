import json
c=["cartographer","reviewer"]
def r(i,t,b=None,f=c):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    return d
json.dump([
r("two-trims","The trim tunnels shows the whole map with the ceilings off. The trim under-platform is only for the cave floor under the raised wooden platform at the cave's north-east door; take nothing else from it."),
r("raised-platform","A wooden platform on posts at -2.8 yalms, 3 to 4 yalms over the cave floor, in front of door _mkh, with a ladder at its side. It is upper floor (P5). The cave floor runs on under it.",[258.5,216,264,221]),
r("tunnel-behind-door","The short black tunnel behind door _mkh. The data has floor in it, the game map does not draw it, and the brief lists no exit or passage there.",[263.5,212.5,267,217.5]),
r("hut-roof","The roof of an open hut (P4 in the brief) is removed and is no floor. The wooden stage under it, with a short ramp to the south-east, is floor. The dark things on it are shelves and crates.",[248.5,217,256.5,224.5]),
r("ceilings-in-levels","P7 in the brief, at 6 to 7 yalms, is the top of the ceiling and no floor. P9 is stacked crates. Neither is a bridge: draw nothing for them.",[308,260,313,265]),
r("upper-hall-p20","P20 in the brief, 8 to 8.7 yalms in the north-west corner of the upper hall, is no bridge: in 3D only crates, shelves and a hanging rack are there. The hall is one floor at 6 yalms. The round thing in its middle is a stone furnace with a chimney (P16).",[290,208,302,221]),
r("plank-strip","The dark strip along the west corridor is planking less than 0.1 yalm over the floor: no edge and no drop.",[166,240,199,253]),
r("west-end-differs","The data turns north at the west end to door _4kv, the passage to 164/2; the game map draws a straight end there.",[164,238,172,251]),
r("nothing-removed","No shape the game map draws is removed by the trims.",None,["reviewer"]),
],open("out/handoff.json","w"),indent=1)
