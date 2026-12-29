p='out/report.md';s=open(p).read()
a=s.index('- The small dark dots');b=s.index('- The two zone markers')
s=s[:a]+'''- The small dark dots where pale lines meet (F005, for compose) now show at more joins, as more lines are pale: for instance at (881, 941), (872, 946), (909, 1167), (913, 1177), (1080, 1102) and (1138, 1145). The lines do meet there; no role can mend it.
'''+s[b:]
open(p,'w').write(s)
