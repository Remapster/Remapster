import json
def c(box,why,**k): return {"op":"cut",**k,"box":box,"why":why}
A="ceilings and upper walls over the floor the data reaches: "
W="ceilings of floor the data cannot reach (so `above` has nothing to stand on): "
ops=[
c([183,0,512,205],A+"the north and the exits there",above=3),
c([191,205,512,250],A+"the ways of G-7 to J-7",above=3),
c([183,250,227,268],A+"the way to the foot of the first climb",above=3),
c([250,250,512,292],A+"the middle and the east bank of the H-9 hall",above=3),
c([242,292,512,316],A+"from the foot of the waterfall eastwards",above=3),
c([183,316,512,512],A+"the south",above=3),
c([150,205,191,246],W+"the north-west hall and the clefts round it, floor at 40",h=46),
c([110,205,150,261],W+"the way from the west hall to the north-west hall, floor at 40",h=43.5),
c([150,246,183,268],W+"the ways from the first climb to the halls, floor at 40",h=43.5),
c([110,261,150,307],W+"the west hall and the clefts round it, floor at 40",h=46),
c([150,268,172,291],W+"the ways from the west hall eastwards, floor at 40",h=43.5),
c([150,291,164,307],W+"the way south from the west hall, floor at 40",h=43.5),
c([140,307,164,326],W+"the ledge up the second climb, floor at 50 above 39",h=53.5),
c([164,291,172,300],W+"the tunnel going down to the F-9 hall, floor 38 to 34",h=38.5),
c([172,268,185,300],W+"the lower end of that tunnel, floor 34 to 30",h=34),
c([185,268,227,306],W+"the F-9 hall and its pool, floor at 30",h=36),
c([185,306,227,316],W+"the way out of the F-9 hall, floor at 30",h=33.5),
c([227,305,242,316],W+"the tunnel going down to the H-9 hall, floor 29 to 23",h=28.5),
c([227,292,242,305],W+"the same tunnel further down, floor 22 to 20",h=23.5),
c([227,250,250,292],W+"the west bank and water of the H-9 hall, floor at 20",h=23.5)]
json.dump({"format":"remapster-trim/2","trims":[{"name":"caves","why":"the whole cave in one picture: no floor lies over other floor","target":[{"source":"main","level":0}],"ops":ops}]},open('out/trim.json','w'),indent=1)
