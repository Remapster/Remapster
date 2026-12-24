import json
roofs=[([215.7,216.0,221.0,223.0],[16,19.5],"343"),([207.5,201.5,213.8,208.5],[16.1,19.5],"342"),([191.7,196.3,198.7,200.4],[16.1,19.5],"338"),
([410.9,234.5,415.0,241.8],[10.1,13.4],"339"),([404.3,223.0,410.5,229.4],[10.1,13.4],"340"),([125.8,214.1,130.0,221.1],[12.1,15.4],"341"),
([185.4,260.5,191.9,263.2],[12.1,15.4],"336"),([170.6,260.5,175.0,263.2],[12.1,15.4],"330"),([358.2,238.1,363.6,245.1],[6.1,8.6],"332"),
([358.2,219.0,362.8,229.9],[6.1,8.0],"331"),([169.0,251.0,177.5,254.5],[12.1,13.6],"333"),([131.5,241.5,148.0,260.0],[11.9,13.3],"327")]
nf=[{"op":"notfloor","box":b,"h":h,"why":f"the porch roof over the upper door of room {r}: a roof, it hides the walkway under it" if r!="327" else "the porch roof of the Tanners' Guild and the wall ledges over its walkway: no way leads up to them"} for b,h,r in roofs]
bal={"box":[356.0,176.0,371.6,191.6],"h":[5.2,7.4]}
walk=[dict(source="main",box=b,h=h) for b,h in [([126.0,239.0,152.0,263.5],[8.6,9.3]),([188.0,236.0,203.5,251.0],[8.6,9.3]),([181.0,207.5,190.0,227.5],[10.6,13.1])]]
json.dump({"format":"remapster-trim/2","trims":[
 {"name":"street","why":"the streets and squares, and the ground floor of the shops and houses",
  "target":[{"source":"main","level":0},{"source":"sub","level":0}],
  "exclude":walk+[dict(source="main",**bal),{"source":"sa327"}],
  "ops":[{"op":"cut","above":2,"why":"roofs, upper storeys and raised walkways over the streets and the ground floors"}]},
 {"name":"walkways","why":"the raised walkways along the house fronts, the tavern's balcony and the upper storeys they lead to",
  "target":[{"source":"main","level":k} for k in (1,2,3)]+walk+[dict(source="main",**bal)]+[{"source":"sub","level":k} for k in (1,2)]+[{"source":"sa327"}],
  "ops":[{"op":"cut","above":2,"why":"roofs over the walkways and the upper storeys"}]+nf}]},open("out/trim.json","w"),indent=1)
