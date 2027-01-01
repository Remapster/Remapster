import subprocess,re
# finest drop position per row/col via measure at
def at(pts):
    out=subprocess.run(['./mgpy','measure.py','at','--trim','L0',*[str(v) for p in pts for v in p]],capture_output=True,text=True)
    return out.stdout+out.stderr
print(at([(672,1079),(672,1081)])[:600])
