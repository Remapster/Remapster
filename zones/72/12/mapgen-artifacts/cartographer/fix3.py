import json
p='scratch/gen.py'; s=open(p).read()
s=s.replace('nw+=door(104','nw+=door(102,864,704,True)+door(104')
s=s.replace('L915,892 L949,892"),','L915,892 L949,892"),\n("wall-tac3a0",B,"M868,899 L871,901 L871,904 L868,906 L865,904 L865,901 Z"),\n("wall-t8e604",B,"M924,899 L927,901 L927,904 L924,906 L921,904 L921,901 Z"),')
open(p,'w').write(s)
