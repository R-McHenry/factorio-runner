#!/bin/bash
cd /home/runner/factorio-toolkit; python -m fk game --sim --folder ${F:-.game/main} --file challenge/lua/rings.lua -40,60,core 54,20,black -57,21,blue 2>&1
