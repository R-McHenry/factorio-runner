#!/bin/bash
# try.sh FOLDER PLAN : the plan from a fresh start, its lines without the carries, then the rates
cd ~/factorio-toolkit/challenge; ./play.sh $1 $2 | cut -c1-170 | grep -v "carry\|it never started\|^play:"; ./look.sh $1 | head -${3:-30}
cd ..; export PYTHONPATH=$PWD; python -m fk sim table .game/$1/plays/$(basename $2 .plan).jsonl --items ${4:-electronic-circuit,iron-gear-wheel,iron-plate,copper-plate,power} | grep "^[0-9]h"; python -m fk alerts --sim --folder .game/$1 | cut -c1-600
