# load 6: from the kept save (48.2 h) the defence first of all.  Every line here is a build order the first try had already proved.
set -x
/tmp/p lib/g.py load keep20 | tail -4 | cut -c1-900
/tmp/p seed/s42.py go; /tmp/p lib/first.py; /tmp/p /tmp/dropg.py
/tmp/p lib/swap.py 21,-28 iron-chest
bash fort_time.sh 3 3
