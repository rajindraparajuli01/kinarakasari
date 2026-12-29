P=/home/user/bpyenv/bin/python
$P kit.py worlds.py all 67 8 > worlds.log 2>&1
WIDE=1 $P kit.py planets.py all 67 8 > planets.log 2>&1
grep -c frame worlds.log planets.log
