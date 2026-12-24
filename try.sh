#!/bin/bash
# try.sh FOLDER PLAN : the plan from a fresh start, its lines without the carries, then the rates
cd ~/factorio-toolkit/challenge; ./play.sh $1 $2 | cut -c1-170 | grep -v "carry\|it never started\|^play:"; ./look.sh $1 | head -${3:-30}
