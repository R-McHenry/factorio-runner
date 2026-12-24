#!/bin/bash
# net.sh FOLDER : what the logistic networks hold
cd ~/factorio-toolkit; export PYTHONPATH=$PWD; python -m fk game --sim --folder .game/$1 'local t={} for _,n in pairs(game.forces.player.logistic_networks.nauvis or {}) do local c={} for _,i in pairs(n.get_contents()) do c[#c+1]=i.name.."="..i.count end t[#t+1]="net "..table.concat(c," ") end rcon.print(table.concat(t,"\n"))'
