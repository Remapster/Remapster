p="scratch/build.py"; s=open(p).read()
s=s.replace("# earth: at", """obelisks = {"wall-tba949": (779, 751), "wall-ta4a3f": (1291, 751), "wall-t5598b": (1291, 1263), "wall-ta9111": (779, 1263)}
OB = {k: [(x, y), (x + 10, y), (x + 10, y + 10), (x, y + 10)] for k, (x, y) in obelisks.items()}

# earth: at""",1)
s=s.replace("open_d, rock_e))","open_d, rock_e, *OB.values()))")
s=s.replace('rock_e, N)]:','rock_e, N)] + [(k, p, B) for k, p in OB.items()]:')
open(p,"w").write(s)
