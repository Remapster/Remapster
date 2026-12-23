v(){ ./xi crop 235 0 $1 $2 --zoom $3 --maps $4 --ruler | grep -o 'views/.*x[0-9]-ruler.png'; }
v 440,1280 660,1580 4 map; v 640,1240 790,1370 6 map; v 310,1000 430,1140 6 map; v 310,1000 430,1140 6 texture-overlay; v 640,1240 790,1370 6 height-overlay;v 440,1280 660,1580 3 original-overlay
