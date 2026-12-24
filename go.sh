# the standing round: workshops on the whole list, defence first, the rest rebuilt beside it.   go.sh ROUNDS
KEEP=1 ARMS=all bash /home/runner/factorio-toolkit/challenge/dl.sh $1 70 > /tmp/dl.log 2>&1; grep "LOW\|killed" /tmp/dl.log | tail -5; grep "missing" /tmp/dl.log | tail -1 | cut -c1-160; tail -9 /tmp/dl.log | cut -c1-330
