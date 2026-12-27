p='out/report.md'; s=open(p).read().split('\n',4)
open(p,'w').write("""# Review r0 of 160/2, Den of Rancor, after the zone review

The 19 listed cells looked at again. F002 (red arrow) and F003 (lantern pillar) are fixed. F001, the hard-cut north end of the unreached chamber, stays open as low: the cartographer has not run since. Nothing new. That the pillar matches 160/1 I judge by the radius F003 names, as I see only this map.

"""+s[4])
