cd ~/factorio-toolkit/.game/main; C=../../challenge
date -u +%T; ~/bin/fk game --file $C/lua/home.lua --sim | cut -c1-560
~/bin/fk game --file $C/lua/silo.lua --sim | tail -3
~/bin/fk game --file $C/lua/kite.lua --sim | tail -1 | cut -c1-300
~/bin/fk game --file $C/lua/fsil.lua --sim
bash ../loops.sh | grep "^44\|^46\|^67\|^made" ; bash ../st.sh | grep "^made\|^labs"
~/bin/fk game --file $C/lua/makers.lua --sim | grep "shortage" | cut -c1-130
