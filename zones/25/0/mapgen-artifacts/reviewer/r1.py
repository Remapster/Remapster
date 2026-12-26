import json,re
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All six findings of the last review are put right. The three ramps at J-11 are open to the eye, trees and mountains stand clear of walls and of each other, the river fades out, and the south-east coast follows the data. Nothing new was found."
d['changes']=[
{"id":"F001","status":"fixed","why":"The trees named stand with their crowns on the floor and the wall lines run on in full view. conifer-131 and conifer-157 are left out, as well as conifer-145: the pocket at G-7 and the beach are too low for a tree of the stencil's size, which is a good reason."},
{"id":"F002","status":"fixed","why":"mountain-11 and mountain-12 stand side by side and only tips of legs meet; the hills at F-6, H-6 and K-9 stand beside the mountains."},
{"id":"F003","status":"fixed","why":"The gaps at (1231,1425), (1296,1392) and (1329,1360) are clear with bare floor on both sides, and the trees of the column stand apart. Leaving out conifer-156 is right, as it had no free place."},
{"id":"F004","status":"fixed","why":"Both banks taper and the water fades out between them."},
{"id":"F005","status":"fixed","why":"wall-63 goes round the headland and on to (1634,1853), on the shore in the texture, and water.sea has the same edge."},
{"id":"F006","status":"fixed","why":"The ladder is a small light shape that ends clear of wall-45, and the lookout stands free."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),len(d['new']),re.findall(r'\bart\b',json.dumps(d)))
