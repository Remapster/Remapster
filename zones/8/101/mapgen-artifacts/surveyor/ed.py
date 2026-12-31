import re
s=open("scratch/mk.py").read()
s=s.replace('{"op":"cut","above":4,"box":[196,131,242,181]','{"op":"cut","above":7,"box":[199,138,240,179]')
s=s.replace('{"op":"cut","above":2,"box":[155,292,184,322],"why":"roof of the south-west tunnel and the rock over its mouth"},','{"op":"cut","above":2,"box":[155,300,178,322],"why":"roof of the south-west tunnel"},\n{"op":"cut","above":2,"box":[173,294.5,184,320],"why":"roof of the south-west tunnel at its mouth, and the rock over it"},')
s=s.replace('[321,293,370,397]','[321.5,293.5,370,397]')
open("scratch/mk.py","w").write(s)
