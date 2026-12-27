import subprocess,re
def f(pts):
  o=subprocess.run(["./mgpy","measure.py","at",*[str(v) for p in pts for v in p],"--trim","upper"],capture_output=True,text=True).stdout
  return " ".join("%s:%s"%(a if pts[0][0]!=pts[1][0] else b,c) for a,b,c in re.findall(r"^\s+([\d.]+)\s+([\d.]+)\s+(-?[\d.]+)$",o,re.M))
print("entr",f([(1280,y) for y in range(776,972,2)]))
print("nw N",f([(x,864) for x in range(896,966,2)]))
print("nw W",f([(864,y) for y in range(896,966,2)]))
print("se E",f([(1184,y) for y in range(1152,1082,-2)]))
print("se S",f([(x,1184) for x in range(1152,1082,-2)]))
print("ne N",f([(x,864) for x in range(1152,1082,-2)]))
