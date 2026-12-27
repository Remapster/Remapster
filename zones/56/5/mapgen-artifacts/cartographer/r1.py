import re,json
p='out/drawing.svg';s=open(p).read()
new={
'floor-7':'M1165,872 L1165,864 L1174,864 L1174,845 L1158,845 L1159,872 Z',
'ledge-13':'M1158,845 L1174,845 L1174,864 L1165,864 L1165,872',
'ledge-14':'M1159,872 L1165,872',
'floor-13':'M883,1176 L883,1184 L873,1184 L873,1203 L890,1203 L889,1176 Z',
'ledge-23':'M890,1203 L873,1203 L873,1184 L883,1184 L883,1176',
'ledge-24':'M889,1176 L883,1176',
'ledge-7':'M987,888 L986,877 L985,870 L985,867 L992,864 L992,858 L979,858 L978,866 L979,870 L985,870',
'ledge-12':'M1096,933 L1106,933 L1113,932 L1116,932 L1119,939 L1125,939 L1125,926 L1117,925 L1113,926 L1113,932',
'ledge-15':'M1060,1159 L1062,1171 L1063,1178 L1063,1181 L1056,1184 L1056,1190 L1069,1190 L1070,1182 L1069,1178 L1063,1178',
'ledge-20':'M952,1115 L942,1115 L935,1116 L932,1116 L929,1109 L923,1109 L923,1122 L931,1123 L935,1122 L935,1116'}
for i,d in new.items():
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s);assert n==1,i
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='storage-decks':
        e['text']="Seven timber decks (19.2 yalm) stand in four corner caves, on floor-L1. They lie along the cave's wall and do not run from wall to wall, whatever the brief's table says, so the cave's wall behind them stays solid. Five have a flight of steps, drawn as plain floor between two lines, open at its foot: x 847-856 y 864-872; x 872-882 y 864-872; x 847-857 y 1176-1184; x 1176-1184 y 1167-1176; x 1176-1184 y 1192-1201. The deck in the north-east cave and the eastern one in the south-west cave have no steps in the data: their edge is closed all round, a drop of 4 yalm, and nothing in the data leads up. That is meant. The barred stores under the decks are not drawn."
    if e['id']=='cave-ledges':
        e['text']="In each round cave a ledge parts the high half from the low half and ends in a solid rock, 18 to 19 yalm high, drawn closed, with the floor's colour inside. Between the rock and the cave's far wall the way is open on purpose: the ground slopes from 16 to 12 yalm over about 18 yalm, measured in all four caves, so people should be able to walk round it both ways. It should get no one-way arrow. The other three caves are the same shape, turned."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"Right, the height map has no steps there. floor-7 now ends at x 1165 and floor-13 at x 883. ledge-13 and ledge-23 turn there and run to the end of ledge-14 and ledge-24, so both decks are closed. I measured the flights of the other five decks: all rise evenly, and they stay as they are.","changed":["floor-7","ledge-13","ledge-14","floor-13","ledge-23","ledge-24"]},
{"id":"F002","reply":"fixed","text":"The line now goes on round the rock's fourth side and back to the ledge, in all four round caves. The way round the rock on its far side stays open.","changed":["ledge-7","ledge-12","ledge-15","ledge-20"]}],open('out/replies.json','w'),indent=1)
