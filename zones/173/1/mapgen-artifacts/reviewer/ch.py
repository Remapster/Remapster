import json
p='out/review-delta.json';d=json.load(open(p))
d["changes"]=[{"id":i,"status":"fixed","why":w} for i,w in [
("F001","Both bridges have the same plain tone as the ledges at their ends, with no tone edge across the walkway."),
("F002","wall-tf4e81 comes in to the south pit's rim on both sides and follows it; no floor is left between pit and wall."),
("F003","The floor no longer has a darker tone at x 150; the way west goes on in the plain floor colour and fades out."),
("F004","outcrop-1 and outcrop-2 stand on the two tall outcrops. rock-1 is out because F008 asks for it, and that is right: it marked a low mound."),
("F005","The hall has the plain floor colour from the west end to the ramp; the patches on the bridges and the edge near (1222, 1040) are gone. Map 173/2 is not in this folder, so the seam itself was not compared."),
("F006","wall-6 to wall-9 carry the hall's edges under both bridges as dashes and meet the solid lines at each side."),
("F007","The ring is now a ribbed shell at the same place and reads as one, clear of the pools. Whether shape and size match the shell of map 173/2 could not be compared: that map is not in this folder."),
("F008","rock-1 to rock-5 are gone. The two rocks left stand on outcrops about 5 yalms high that one walks round (F004), not on low mounds.")]]
json.dump(d,open(p,'w'),indent=1)
