# sh sheet.sh hole -> sheet.jpg of all test frames
rm -rf /tmp/_s; mkdir /tmp/_s; i=0; for f in out/$1_*/t*.jpg; do cp $f /tmp/_s/$(printf %02d $i).jpg; i=$((i+1)); done; ffmpeg -v error -y -framerate 1 -i /tmp/_s/%02d.jpg -vf scale=270:-1,tile=${2:-9}x${3:-2} -frames:v 1 sheet.jpg
