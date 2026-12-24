#!/bin/bash
# ship.sh FOLDER PLATFORM ITEM=N ...: when the rocket is ready, fill its cargo from the network as a player would and send it to the platform
F=$1; P=$2; shift 2
cd "$(dirname $0)/.."; G="python -m fk game --sim --folder $F --file challenge/lua/ship.lua"
for i in $(seq 40); do $G s=1 | grep -q "status 7" && break; sleep 1; done
for a in "$@"; do python -m fk carry ${a%=*} ${a#*=} in @0,-55 --name rocket-silo --inventory rocket_silo_attached_cargo_unit --sim --folder $F; done
$G to=$P
