#!/bin/bash
# swap.sh OLDDIR LAYER...: takes up in the running game what a layer no longer has (or has turned round) and pastes the new layer
cd /home/runner/factorio-toolkit; S="--sim --folder .game/main"; O=$1; shift
python - $O "$@" <<'P'
import sys
def rd(p):
    d={}
    for l in open(p):
        f=l.split()
        if f and f[0]=='e': d[tuple(map(int,f[3].split(',')))]=(f[2],*f[4:])
    return d
P=[]
for n in sys.argv[2:]:
    a=rd(f"{sys.argv[1]}/{n}.fkp"); b=rd(f"challenge/out/{n}.fkp"); P+=[(c,a[c][0]) for c in a if a[c]!=b.get(c)]
open("/tmp/swap.lua","w").write("local s=game.surfaces.vulcanus local n=0 for _,c in ipairs({"+",".join('{%d,%d,"%s"}'%(*c,k) for c,k in P)+"}) do for _,e in pairs(s.find_entities_filtered{position={c[1]+.5,c[2]+.5},force='player'}) do if e.type=='entity-ghost' and e.ghost_name==c[3] then e.destroy() n=n+1 elseif e.valid and e.name==c[3] then e.order_deconstruction('player') n=n+1 end end end rcon.print(n..' taken up')")
P
python -m fk game $S --file /tmp/swap.lua; sleep 5
for l in "$@"; do timeout 60 python -m fk paste challenge/out/$l.fkp @0,0 ghosts $S | tail -2; done
