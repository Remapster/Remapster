from pathlib import Path
import re
p=Path('out/drawing.svg'); s=p.read_text()
def d(id,new):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%id, lambda m:m[1]+new, s); assert n==1,id
d('floor-16','M880,999 L920,999 L920,997 L916,992 L916,979 L960,979 L960,1069 L916,1069 L916,1056 L920,1051 L920,1049 L880,1049 C868,1049 858,1038 858,1024 C858,1010 868,999 880,999 Z')
d('wall-t61e1f','M960,1011 L960,979 L916,979 L916,973 L871,973 L843,1000 L837,1010 L837,1037 L843,1048 L871,1075 L916,1075 L916,1069 L960,1069 L960,1037')
i=s.index('</g>',s.index('id="wall-t61e1f"'))
add=''.join(f'<path id="{k}" class="rm-s-wall_built" data-layer="walls" d="{v}"/>\n' for k,v in [
 ('ledge-24','M916,979 L916,992 L920,997 L928,998'),('ledge-25','M916,1069 L916,1056 L920,1051 L928,1050')])
assert 'ledge-24"' not in s and 'ledge-25"' not in s
s=s[:i]+add+s[i:]; p.write_text(s)
