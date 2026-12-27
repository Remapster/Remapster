import json
T=[ # name, cut box, [(box,h)]
("the west tunnel, G-6 to G-7",[186,185.5,205,230],[([194,185.5,200,200],[5,13.3]),([200,185.5,204.6,190],[5,10.6]),([192,200,197.5,205.6],[0,9.9]),([186,200,192,222],[-1,13.3]),([192,215,200,230],[0,21.3]),([200,225.5,204.6,230],[13,18.6])]),
("the tunnel to the Cloister of Gales",[194,143.5,206,157],[([194,143.5,206,152],[-1,13.3]),([194,152,197.5,157],[0,10.6])]),
("the tunnel east of the north-west field",[226.5,162,238,174],[([232,162,238,174],[4,13.3]),([226.5,170.5,232,174],[4,10.6])]),
("the tunnel to Gustav Tunnel",[291.5,159.5,310,182],[([291.5,159.5,310,182],[-8.5,5.3])]),
("the tunnel to the Valley of Sorrows, from the east field",[306.5,258.5,336.5,270],[([306.5,258.5,336.5,270],[-9,5.3])]),
("the tunnel to the Valley of Sorrows, from the beach",[283.5,290.5,312.5,301.5],[([283.5,290.5,312.5,301.5],[-8.5,5.3])]),
("the tunnel to Kuftal Tunnel",[207.5,313.5,221,333.5],[([207.5,313.5,216,333.5],[-8.5,5.3]),([216,313.5,221,318],[-3,2.6])]),
]
sel=[{"source":"main","box":b,"h":h} for _,_,s in T for b,h in s]
json.dump({"format":"remapster-trim/2","trims":[
 {"name":"field","why":"the open land under the sky, nothing removed: cliffs and hills whole","target":[{"source":"main"}],"exclude":sel,"ops":[]},
 {"name":"tunnels","why":"the seven tunnels through the hills, opened from above; beside them the land as in field","target":sel,
  "ops":[{"op":"cut","above":3,"box":c,"why":n+": its ceiling and the hill over it"} for n,c,_ in T]}]},open("out/trim.json","w"),indent=1)
