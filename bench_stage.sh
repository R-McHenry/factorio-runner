#!/usr/bin/env bash
# BENCH ONLY: a stage built by the hub from a hold filled for free, technologies given (weapons only as far as red and green go).  bench_stage.sh FOLDER STAGE [ITEM=N ...]
cd "$(dirname "$0")/.."; D=.game/$1; ST=$2; f=$1; shift 2; G="python -m fk game --sim --folder $D --file"; export FK_CHECKPOINT_HOURS=0
python -m fk sim stop --folder $D >/dev/null 2>&1; rm -rf $D
python - "$ST" "$f" "$@" <<'P'
import json,sys,re
b=json.load(open(f"challenge/out/{sys.argv[1]}_bom.json")); b.pop("cargo-bay",0); b.pop("space-platform-hub",0)
b["space-platform-foundation"]=int(re.search(r"\d+",open(f"challenge/out/{sys.argv[1]}_floor.lua").read()) and sum(int(r.split(",")[2])-int(r.split(",")[1])+1 for r in open(f"challenge/out/{sys.argv[1]}_floor.txt").read().split()))+100
b.update({"iron-plate":600,"copper-plate":400,"steel-plate":300,"iron-gear-wheel":100,"firearm-magazine":200})
for a in sys.argv[3:]:
    k,v=a.split("="); b[k]=int(v)
t=open("challenge/lua/start.lua").read(); i=t.index("local KIT={"); j=t.index("-- known from the start")
t=t[:i]+"local KIT={"+",".join('{"%s",%d}'%kv for kv in b.items())+"}\n"+t[j:]
t+='\nF.research_all_technologies() for n,x in pairs(F.technologies) do if n:find("^physical%-projectile%-damage") or n:find("^weapon%-shooting%-speed") or n:find("stronger") then local l=tonumber(n:match("(%d+)$")) if l and l>2 then x.researched=false end end end for n in pairs(game.planets) do F.unlock_space_location(n) end\n'
open(f"/tmp/kit_{sys.argv[2]}.lua","w").write(t)
P
python -m fk sim start --kickoff --kit /tmp/kit_$f.lua --folder $D | tail -2 | cut -c1-300
challenge/build.sh $f $ST 2m | grep "short\|laid"; python -m fk sim run 3m --folder $D > /dev/null; $G challenge/out/${ST}_floor.lua surface=platform-1 | tail -1; $G challenge/lua/floorfix.lua surface=platform-1; $G challenge/lua/status.lua | grep "ghosts\|power"
