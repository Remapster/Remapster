import json
nf=lambda why,**k:dict(op="notfloor",**k,why=why)
lowT=[
 {"source":"sa317","h":[-5,2]},{"source":"sa320","h":[-5,2]},{"source":"sa316","h":[-2.5,2]},
 {"source":"main","box":[247,182,252,208],"h":[-5.5,-4]},
 {"source":"main","box":[326,223,337,232],"h":[-9,-3.5]},
 {"source":"main","box":[267.6,163.3,277.6,170],"h":[-5.5,-3]}]
under=[
 {"source":"sa317","box":[186,182,198.5,193],"h":[-5,-4]},{"source":"sa320","box":[201.5,182,214.5,193],"h":[-5,-4]},
 {"source":"sa316","box":[202.5,211,215,217],"h":[-2.5,-1]}]+lowT[3:]
scen=[dict(op="drop",ids=['0:118', '0:119', '0:102', '0:103', '0:104', '0:105', '0:203', '0:204', '0:205', '0:206', '0:207', '0:208', '0:209', '0:210', '0:211', '0:212', '0:213', '0:214', '0:215', '0:216', '0:217', '0:218', '0:219', '0:220', '0:221', '0:222', '0:245', '0:246', '0:247', '0:200', '0:292', '0:293', '0:294', '0:295', '0:296', '0:297', '0:298', '0:299', '0:300', '0:350', '0:351', '0:352', '0:353', '0:354', '0:355', '0:356', '0:357'],why="towers, works and huts across the river and the far south-east cliffs: never reached, and not on the game map")]
street=[
 nf("the front roofs of the two warehouses",box=[184,187,216,194],h=[6,8.3]),
 nf("tops of the five market tents",ids=["0:115","0:120","0:121","0:136","0:137"]),
 nf("porch roofs of the agency, north and west doors",ids=["0:114"],h=[4.5,15]),
 nf("porch roof of the agency's east door",ids=["0:114"],box=[215,203,227,217.5],h=[0,4.6]),
 nf("porch roof of the agency's south door",ids=["0:114"],box=[198,217.5,226,229],h=[0,4.6]),
 nf("porch roof and awning of the shop at (163, 222)",ids=["0:111","0:153","0:149"],h=[4,6.5]),
 nf("porch roof and awning of the shop at (314, 182)",ids=["0:117","0:151"],h=[7,11.5]),
 nf("porch roof and awning of the shop at (306, 156)",ids=["0:116","0:152"],h=[9,11.6]),
 nf("porch roof and awning of the shop at (340, 187)",ids=["0:123","0:150","0:146"],h=[11,13.6]),
 nf("roof ledges of the restaurant",ids=["0:106"],h=[8.5,13.5]),
 dict(op="cut",above=2.5,why="roofs, porches and tent tops over the floors"),
 dict(op="keep",ids=["0:192","0:193"],why="the two ore heaps the game's map draws; no floor under them"),
 dict(op="keep",ids=["0:170","0:173","0:174","0:175","0:178","0:179","0:180","0:181","0:184","0:185","0:199","0:177","0:183"],why="the cliffs round the town, whose foot the game map draws"),
 dict(op="keep",ids=["0:35","0:36","0:37"],why="the high ground east of Beligen Square, whose edge the game's map draws; no floor under it"),
]+scen
lower=[dict(op="cut",h=1.3,why="everything from the upper storeys and Harbor Way up"),
 dict(op="cut",above=2,box=[247,182,252,208],why="the vault of the passage under Harbor Way"),
 dict(op="cut",above=2,box=[326,223,337,232],why="the stair landing over the way to Beligen Square"),
 dict(op="drop",box=[267.6,163.3,277.6,171.3],h=[-3.4,1.3],why="the wooden loading platform and its load, over the yard's floor"),
 dict(op="keep",ids=["0:192","0:193"],why="the two ore heaps the game's map draws; no floor under them")]+scen
json.dump({"format":"remapster-trim/1","layers":[
 {"name":"street","why":"the port's streets, bridges and shops, with the upper storeys of the warehouses and the agency","target":[{"source":"main"},{"source":"sub"}],"exclude":under,"ops":street},
 {"name":"lower","why":"the lower storeys of the warehouses and the agency, and the ways under Harbor Way, the Beligen stair landing and the loading platform","target":lowT,"ops":lower}]},open("out/trim.json","w"),indent=1)
