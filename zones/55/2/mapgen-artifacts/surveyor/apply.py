import json
t=json.load(open('out/trim.json'));o=t['trims'][0]['ops'][:1]
t['trims'][0]['why']="the whole map: shores, caves and the ship between them, with rock ceilings, cliffs, trees and sails taken away"
W='ground that runs on inside a closed rock (%s); no way in from any side, people only reach the top or walk round it'
for k,b,h in [('P60',[262.16,158.8,264.67,161.2],[.3,6.47]),('P29',[238.31,183.84,242.08,186.53],[.1,4.23]),('P10',[297.72,225.65,300.48,229.5],[.3,5.05]),
('P11',[207.66,186.11,209.98,189.39],[0,5.11]),('P25',[257.77,203.41,260.17,206.7],[.1,2.48]),('P140',[312.9,242.91,315.91,245.63],[.3,3.87]),('P42',[294.35,223,296.94,224.96],[0,4]),
('P20',[250.2,187.7,254.5,191.3],[.1,2]),('P39',[243.2,303.9,247.7,306.2],[5.5,10.1]),('P53',[310.5,277.2,314.1,279.2],[.3,3.4]),('P103',[187,163,189.3,165.4],[9.5,9.9]),('P106',[265.1,202,267.8,204],[1.7,2.4])]:
    o.append({"op":"notfloor","box":b,"h":h,"why":W%k})
t['trims'][0]['ops']=o;json.dump(t,open('out/trim.json','w'),indent=1)
