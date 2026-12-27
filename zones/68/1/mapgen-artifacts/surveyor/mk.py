import json
from shapely.geometry import shape
W="bulges of the rock walls, roots and pillar tops 3 yalm and more over the "
R=[("west tunnels",[176,237,207.5,285],[3.6,15]),
("bend at the north end of the west tunnels",[198,229,207.5,237],[4.5,15]),
("west chamber and the ways round it",[210,245,233,285],[5,15]),
("great cave",[232.5,261.4,282.5,302],[5.5,20]),
("north-west way, upper part",[209,212,219,233],[33.2,45]),
("bend of the north-west way, west half",[212,234,217,239],[20,26]),
("bend of the north-west way, east half",[217.5,233.5,222,239],[22.9,26]),
("north caves and tunnels",[245,211,281,249.6],[29.9,46]),
("north-east chamber and the way to its exit",[281,229,319,268],[33.4,45]),
("south-east cave and its tunnels",[293,262,324,317],[29.9,40]),
("east cave, over its upper terrace",[324,257,335,270],[32.5,40]),
("upper end of the ramp from the north to the great cave",[261,249,267,254.5],[38,43]),
("lower end of the ramp from the north to the great cave",[261,256.5,265,261],[17.5,21]),
("lower end of the ramp from the great to the south-east cave",[284,277.5,288,282],[17.5,21]),
("upper end of the ramp from the great to the south-east cave",[289.5,277,294.5,282],[38,43]),
("south ramp, its bend",[273,308.5,277.5,313],[17.9,20]),
("south ramp, below its bend",[273.5,313.8,278.5,318],[20,23]),
("south ramp, its middle",[279.5,312.5,284,315],[30,33]),
("south ramp, its upper end",[289,310.5,292.9,315.3],[28.9,32])]
ops=[{"op":"cut","above":3,"why":"rock ceilings over the caves and tunnels"}]
ops+=[{"op":"notfloor","box":b,"h":h,"why":W+n} for n,b,h in R]
ops+=[{"op":"notfloor","box":b,"h":[-1.3,1.3],"why":"a fallen trunk lying on the floor of the great cave; the floor beside it shows"} for b in ([238.2,267.1,242.5,270.6],[269.5,289.4,273.8,292.9])]
ops+=[{"op":"notfloor","box":b,"h":[-2.5,-1.55],"why":"ground buried under the stone platform round the pit; the platform's own top, 1 to 2 yalm higher, is the floor there and shows"} for b in ([259.9,275.9,262,284.1],[264.4,275.9,268.1,284.1])]
t={"format":"remapster-trim/2","trims":[{"name":"cave","why":"all caves and tunnels, their rock ceilings cut away","target":[{"source":"main","level":0}],"ops":ops}]}
json.dump(t,open('out/trim.json','w'),indent=1)
left=0
for f in json.load(open('walkable.geojson'))['features']:
  p=f['properties']; 
  if p['level']==0: continue
  g=shape(f['geometry']); x0,y0,x1,y1=g.bounds
  if not any(b[0]<=x0+.3 and b[1]<=y0+.3 and b[2]>=x1-.3 and b[3]>=y1-.3 and h[0]<=p['h'][0]+.1 and h[1]>=p['h'][1] for _,b,h in R):
    left+=g.area; print(p['level'],p['piece'],p['h'],[round(v,1) for v in g.bounds],round(g.area,1))
print(left)
