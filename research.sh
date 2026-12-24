#!/bin/bash
# research.sh FOLDER: keeps the labs on what the store can pay for; runs until killed
cd "$(dirname $0)/.."; while true; do timeout 30 python -m fk game --sim --folder $1 --file challenge/lua/choose.lua rocketry | grep " h "; sleep 5; done
