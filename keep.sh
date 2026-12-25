#!/bin/bash
# keep.sh NAME: the running play's newest save, kept under a name
D=.game/replay/planner/write/saves; N=$(ls -t $D/play-*.zip | head -1); cp $N $D/$1.zip; cp ${N%.zip}.record.jsonl $D/$1.record.jsonl; echo "$N -> $1"
