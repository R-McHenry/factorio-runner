#!/bin/bash
# goto.sh FOLDER X,Y: the spider walks there; returns when it has arrived
cd "$(dirname $0)/.."; python -m fk game --sim --folder $1 --file fk/library/spider.lua go $2 > /dev/null
for i in $(seq 80); do sleep 0.3; q=$(python -m fk game --sim --folder $1 --file challenge/lua/spider.lua to=$2); echo "$q" | grep -q there && break; done; echo "$q"
