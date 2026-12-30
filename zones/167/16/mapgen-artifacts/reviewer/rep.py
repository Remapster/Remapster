p='out/report.md'; s=open(p).read()
i=s.index('## Routes')
s="""# Review of 167/16, Bostaunieux Oubliette, regeneration ticket for E-09

Second review (r1): the exit to West Ronfaure at E-10 now has its red one-way arrow, so F004 is fixed and the ticket is met. Six cells were looked at again; only E-10 had changed. No finding is open. The other routes and checks below are from r0, when all 28 cells were looked at.

"""+s[i:]
s=s.replace("Raised: no red one-way arrow at the mouth.","The red one-way arrow raised in r0 (F004) is there and points out. Walked again in r1.")
a=s.index("- The way at the exit is only 12 px"); b=s.index("- The zone line itself")
s=s[:a]+"- The red arrow is about 15 px long, the smallest size allowed (0.3), with 1 to 2 px free beside its head. It can be made out at zoom 2, but is easy to miss at normal size.\n"+s[b:]
s=s.replace("The arrow is asked for at the drawn mouth","The arrow stands at the drawn mouth")
open(p,'w').write(s)
