p='out/report.md'; s=open(p).read()
a="Ten tracing settings and six other forms of the trim, one with nothing removed, gave no usable line there."
assert a in s
s=s.replace(a,"I tried twelve tracing settings and six other forms of the trim. The best was a few short pieces along the tunnel with nothing removed, and those follow its ceiling. No line of the natural kind came out in any form of the trim.")
open(p,'w').write(s)
p='out/handoff.json'; s=open(p).read()
a="No trim and no tracing setting I tried changed that in a useful way, not even the untrimmed map."
assert a in s
s=s.replace(a,"No tracing setting I tried changed that in a useful way; the untrimmed map gives only a few short pieces along the tunnel's ceiling.")
open(p,'w').write(s)
