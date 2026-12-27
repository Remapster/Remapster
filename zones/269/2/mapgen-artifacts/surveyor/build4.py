import json,sys
above=float(sys.argv[1])
n=lambda b,h,w:{"op":"notfloor","box":b,"h":h,"why":w}
W="vent shafts high in the cave wall and the wall's upper shoulders, 3 yalm and more over the floor; nobody can climb there"
ops=[{"op":"cut","above":above,"why":"the cave roof over the halls and tunnels"}]
for b in ([160,180,225,262],[160,262,193,312]): ops.append(n(b,[-36.8,-25],W+" (floor here -40)"))
for b in ([225,206,276,250],[277,238,285,250],[240,252,272,312],[206,274,240,312],[193,278,206,312]): ops.append(n(b,[-46,-35],W+" (floor here -50)"))
for b in ([288,180,345,292],[272,264,288,292]): ops.append(n(b,[-56,-44],W+" (floor here -60)"))
json.dump({"format":"remapster-trim/2","trims":[{"name":"caves","why":"the whole map: one storey of cave halls and tunnels, no floor over other floor","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)
