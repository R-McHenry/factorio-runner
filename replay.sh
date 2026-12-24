#!/bin/bash
# what was pasted live after live3, in order
cd ~/factorio-toolkit/.game/main; C=../../challenge; f() { ~/bin/fk "$@" --sim | tail -1; }
f game --file $C/lua/go.lua 137 0
f paste $C/out/east_guard.fkp @0,0 ghosts
f decon 132,-14,132,-14
f paste $C/out/coal3.fkp @0,0 ghosts
sleep 1
f paste $C/out/solid.fkp @0,0 ghosts
f game --file $C/lua/wire.lua on 45.5,50.5 44.5,50.5
f game --file $C/lua/order.lua worker-robots-speed-4 research-speed-4 productivity-module-2
