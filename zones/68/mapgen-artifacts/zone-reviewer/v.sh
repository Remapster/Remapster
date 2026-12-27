v(){ ./mg view 68 $1 --at $2 --yaw $3 --pitch $4 --size 640x480 --gamma 1.8 --out $PWD/scratch/v_$5.png 2>&1 | tail -1; }
v 1 1025,1110 230 -10 a1pillar
v 2 1217,1100 180 -12 b2pillar
v 4 1025,1040 180 -10 c4pillar
v 5 844,975 0 -10 d5pillar
v 7 1290,857 270 -10 e7pillar
v 3 970,1265 90 -10 f3pillar
v 4 1035,1035 135 -15 g4mound
v 1 1010,1095 225 -15 h1mound
v 7 1345,835 270 -15 i7mound
v 2 768,1050 0 -30 j2round
v 5 815,992 270 -10 k5ruin
v 3 940,1280 270 0 l3shrine
