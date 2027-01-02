cd /home/user/blend; U=${2:-0.55}; W=${3:-1920x1080}
t(){ WH=$3 /home/user/bpyenv/bin/python flag.py $1 20 6 $2 > ftex/t$1.log 2>&1 || grep -hE "Error|line [0-9]+, in (shot|mv|<mod)" ftex/t$1.log | tail -3 | sed "s/^/$1: /"; }
export -f t; echo $1 | tr , '\n' | xargs -P2 -I{} bash -c "t {} $U $W"
