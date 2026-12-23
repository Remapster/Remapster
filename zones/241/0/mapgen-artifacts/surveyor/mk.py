import json
G=[{"source":"main","box":[291,188,357,262],"h":[0.5,3.3]},{"source":"main","box":[284,90,357,159],"h":[0.8,3.6]},{"source":"main","box":[253,160,289,260],"h":[-0.8,3.4]},{"source":"sub","box":[238,300,261,313]},{"source":"sub","box":[238,272,253,286]}]
nf=[
 {"op":"notfloor","names":["wi_g_hisasi","wi_g_yane","wi_c_hisasi01","wi_c_yane00"],"why":"eaves and thatch of the four guild shops and the Chocobo Stables: roofs, nobody walks there"},
 {"op":"notfloor","names":["_win_m02"],"why":"palm crowns"},
 {"op":"notfloor","box":[257,352,276,369],"h":[9,15],"why":"top of the rock arch over the road from Bomingo Round to the south"},
 {"op":"notfloor","box":[214,405,230,420],"h":[11,18],"why":"top of the rock arch over the road between the Weavers' and Boneworkers' yards"},
 {"op":"notfloor","box":[237,273,240.5,312.5],"h":[8.3,9.6],"ids":["0:414","0:415","0:416","0:417"],"why":"heads of the four banner posts on the Manustery's west wall"},
 {"op":"notfloor","box":[208.5,317.5,215.5,324.2],"h":[4.3,7],"why":"lintel over the Consulate's doors"}]
trees={"op":"drop","names":["_win_w05l","_win_w04l","_win_w03l"],"why":"trees on the hills: trunks and leaves over the ground; the game's map draws none"}
palms={"op":"drop","names":["_win_m02"],"why":"palms: the crowns hide the street under them"}
eaves={"op":"drop","names":["wi_g_hisasi","wi_g_yane","wi_c_hisasi01","wi_c_yane00","wi_c_yane01"],"why":"eaves and thatch over the porches of the four guild shops and the stables"}
t={"format":"remapster-trim/1","layers":[
 {"name":"street","why":"the town from above: streets, the decks of the Mithra Groves, the Manustery's upper terrace and the shops",
  "target":[{"source":"main"},{"source":"sub"}],"exclude":G,
  "ops":nf+[{"op":"cut","above":3,"why":"roofs, tree canopy and upper walls over streets, decks and shops"},trees,palms,eaves]},
 {"name":"lower","why":"the floor under other floor: the ground under the Mithra Groves' decks and bridges, and the Manustery's two rooms under its terrace",
  "target":G,"ops":[{"op":"cut","above":3,"why":"houses and the terrace over the lower floor"},{"op":"drop","names":['wi_bri04a', 'wi_bri04h', 'wi_bri05a', 'wi_bri05h', 'wi_bri06a', 'wi_bri06h', 'wi_bri07a', 'wi_bri07h', 'wi_bri08a', 'wi_bri08h', 'wi_bri09a', 'wi_bri09h', 'wi_bri10a', 'wi_bri10h', 'wi_bri11a', 'wi_bri11h', 'wi_bri12a', 'wi_bri12h', 'wi_bri13a', 'wi_bri13h', 'wi_bri14a', 'wi_bri14h', 'wi_kirin00a', 'wi_kirin00h', 'wi_m_dai00', 'wi_m_dai00_1', 'wi_m_dai00a', 'wi_m_dai01', 'wi_m_dai01_1', 'wi_m_dai01a', 'wi_m_isu', 'wi_m_ita', 'wi_m_ita00', 'wi_m_ita01', 'wi_m_nuno', 'wi_m_tabel', 'wi_m_tubo', 'wi_ml_body', 'wi_ml_body_1', 'wi_ml_hasira', 'wi_ml_hasira1', 'wi_ml_mado', 'wi_ml_yane', 'wi_ml_yane_1', 'wi_ms_body', 'wi_ms_body_1', 'wi_ms_dai', 'wi_ms_dai_1', 'wi_ms_hasira', 'wi_ms_hasira1', 'wi_ms_yane'],"why":"the decks, bridges and houses of the Mithra Groves, less than 3 yalms over the ground they hide"},trees,palms]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
