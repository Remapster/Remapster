p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
# floors overlap at the hall's mouths, so that no seam shows
r('L1065,983 A58 58 0 0 0 1039,968 L1043,965','L1065,983 L1056,984 L1046,978 L1039,968 L1043,965')
r('L1009,968 A58 58 0 0 0 983,983 Z','L1009,968 L1004,982 L990,988 L983,983 Z')
# west wall of the hall: one stroke with the corridor's west wall
r('d="M979,890 L979,966 L983,983"','d="M979,890 L979,966 L983,983 A58 58 0 0 0 967,1032"')
i=s.index('<path id="wall-t00a5f"'); s=s[:i]+s[s.index('\n',i)+1:]
# past the zone lines
r('L1083,851 L1197,851 L1197,941 L1083,941','L1083,851 L1136,851 L1136,877 L1083,877 L1083,890 L1030,890 L1030,877 L1017,877 L1017,890 L1005,890 L1005,964 L1009,968 L1004,982 L990,988 L983,983 Z M1083,915 L1136,915 L1136,941 L1083,941')
open('scratch/try.svg','w').write(s)
