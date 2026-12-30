cd /home/user/blend; P=/home/user/bpyenv/bin/python; export WIDE=1
$P kit.py sunw.py 1 67 8 >> sunw.log 2>&1
for i in 2 3 4 5 6 7; do $P kit.py sunw.py $i 60 8 >> sunw.log 2>&1; done
