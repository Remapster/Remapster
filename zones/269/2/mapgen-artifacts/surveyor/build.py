import json
c=lambda h,b,w:({"op":"cut","h":h,"why":w} if b is None else {"op":"cut","h":h,"box":b,"why":w})
ops=[
c(-37,None,"cave roof over the upper halls in the west, floor -40"),
c(-46.5,[225,180,345,251],"cave roof over the middle caves in the north, floor -50"),
c(-46.5,[236,251,345,312],"cave roof over the middle hall at 256,264, floor -50"),
c(-46.5,[206,262,345,312],"cave roof over the middle caves in the south, floor -50"),
c(-46.5,[193,275.5,345,312],"cave roof over the bend at 201,283, floor -50"),
c(-56.5,[285,180,345,292],"cave roof over the lower caves in the east, floor -60"),
c(-56.5,[270,180,345,206],"cave roof over the lower chamber at 279,191, floor -60"),
c(-56.5,[272,261,345,292],"cave roof over the lower bend at 283,270, floor -60"),
c(-38.5,[225,251,236,262],"slope from -40 to -50 at 230,254: roof over its upper part"),
c(-42.5,[228,251,236,262],"the same slope: roof over its lower part"),
c(-44,[231,251,236,252.5],"the same slope: roof sliver at 232,251"),
c(-40.5,[197,262,206,275.5],"slope from -40 to -50 at 200,272: roof over its upper part"),
c(-42.5,[193,274,206,275.5],"the same slope: roof over its lower part"),
c(-48.5,[272,251,285,261],"slope from -50 to -60 at 278,257: roof over its upper part"),
c(-52.5,[275.5,251,285,261],"the same slope: roof over its lower part"),
c(-54,[279,259,285,261],"the same slope: roof sliver at 280,260"),
c(-48.5,[276,206,285,231],"slope from -50 to -60 at 281,228: roof over its upper part"),
c(-52,[276,206,285,229],"the same slope: roof over its lower part"),
c(-53.5,[283.5,206,285,227],"the same slope: the roof sinks lowest at its foot"),
]
json.dump({"format":"remapster-trim/2","trims":[{"name":"caves","why":"the whole map: one storey of cave halls and tunnels in three heights, no floor over other floor. Fixed heights, because `above` needs reached floor and this map has none in the data","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)
