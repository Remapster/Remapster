p='out/report.md'; s=open(p).read().splitlines()
s=["- **South-east hall.** The 3D view from (998, 1165) shows the way under its south-west walkway. I took the one under the north-east walkway from the brief's pieces." if l.startswith("- **South-east hall") else l for l in s]
s=[l.replace("In the north-west hall the 3D view shows the sunken floors joining under the walkway.","In both halls the 3D view shows sunken floors joining under a walkway.") for l in s]
open(p,'w').write("\n".join(s)+"\n")
