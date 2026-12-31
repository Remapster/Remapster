s=open('out/handoff.json').read()
a="The four corridor ends in the north and south corridors' side niches have door leaves with nothing behind them, neither door nor exit in the data. "
assert a in s
s=s.replace(a,"The two north corridor ends and the side niches of the corridors have door leaves with nothing behind them, and neither a door nor an exit in the data. ")
open('out/handoff.json','w').write(s)
