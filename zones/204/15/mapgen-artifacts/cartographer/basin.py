import re
F='out/drawing.svg'; s=open(F).read()
for w,l in (('wall-48','ledge-1'),('wall-49','ledge-2'),('wall-50','ledge-3')):
    m=re.search(rf'<path id="{l}"[^>]* d="M(\S+) (A6 6 0 1 )(\d) (\S+)"/>\n?',s)
    s=s.replace(m[0],'')
    # the wall runs start -> far end -> end; the inner end closes it the other way round
    k=re.search(rf'(<path id="{w}"[^>]* d=")([^"]*)(")',s)
    assert k[2].startswith('M'+m[1]) and k[2].endswith(m[4])
    s=s.replace(k[0],f'{k[1]}{k[2]} {m[2]}{1-int(m[3])} {m[1]} Z{k[3]}')
open(F,'w').write(s)
