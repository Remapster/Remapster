import re,subprocess
s=open('drawing.svg').read()
for area,start in (('north-pool','M935,756'),('east-pool','M1164,871'),('south-pool','M935,1036')):
    d=re.search(re.escape(start)+r' [^MZ"]*Z',s).group(0)
    print(area,subprocess.run(['./mgpy','svgq.py','add',area,f'<path id="water-{area}" data-layer="water" class="rm-f-pond rm-s-water_edge" d="{d}"/>'],capture_output=True,text=True))
