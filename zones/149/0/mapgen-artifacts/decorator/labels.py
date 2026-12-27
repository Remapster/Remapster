import json,subprocess
def add(**k): subprocess.run(['./mgpy','svgq.py','label','add',json.dumps(k)],check=True)
def L(i,t,a,p,text,off,al='center',**k):
    add(id=i,type=t,anchor={'map':a},label={'text':text,'offset':off,'align':al,'valign':'middle'},note=p,**k)
L('water.pechune','water_name',[1056,745],'gamemap: printed at (1105, 690)','The Pechune',[49,-55])
L('water.rofeule','water_name',[536,935],'gamemap: printed at (427, 885)','The Rofeule',[-109,-50])
L('place.devils-finger','place',[1251,1016],'gamemap: printed at (1785, 1068)',"Devil's Finger",[390,20],'left',leader={'shape':'straight','start':'dot'})
L('place.maison','place',[530,1152],'gamemap: printed at (370, 1423)','Maison de\nBeaulaurand',[-160,271],leader={'shape':'straight','start':'dot'})
L('building.abbey','building',[1047,1064],'gamemap: printed at (1235, 1547)','Bellenorque Abbey',[188,483],leader={'shape':'straight','start':'dot'})
L('door.elevator','door',[1009,1070],'brief: the lift at the west edge of the abbey hill (E-10)','Elevator',[-90,40],'right')
