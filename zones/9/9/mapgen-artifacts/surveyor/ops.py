import json,subprocess
b=[([240,239.5,272.5,273],"the round hall"),([243.75,232,252.25,240],"the corridor from the north rooms to the hall, behind its portal at y 232"),([232,259.75,240,268.25],"the corridor from the west rooms to the hall, behind its portal at x 232"),([272,243.75,280,252.25],"the corridor from the east rooms to the hall, behind its portal at x 280"),([220,272.5,272,356],"the south corridor and the south room"),([284,212,300,236],"the bend of the north rooms' loop, behind the portals at x 284"),([212,212,236,228],"the bend of the west rooms' loop, behind the portals at y 228"),([276,284,300,300],"the bend of the east rooms' loop, behind the portals at y 284")]
for x,w in b:
    op={"op":"scenery","box":x,"h":[-3,26],"why":w+": nobody gets there (surveyor:only-the-floor-players-reach)"}
    r=subprocess.run(['./mg','trim','9/9','add-op','halls',json.dumps(op)],capture_output=True,text=True); print(r.stdout[-200:],r.stderr[-300:])
