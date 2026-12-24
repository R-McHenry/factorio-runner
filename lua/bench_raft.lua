-- BENCH ONLY: a free platform with everything the raft needs. ARGS: make | fill
local F=game.forces.player
if ARGS.words[1]=="make" then F.research_all_technologies() local p=F.create_space_platform{name="raft",planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack() rcon.print(p.surface.name) return end
local p for _,q in pairs(F.platforms) do p=q end
for n,c in pairs{["space-platform-foundation"]=300,["asteroid-collector"]=4,crusher=3,["solar-panel"]=13,["electric-furnace"]=1,["assembling-machine-2"]=2,inserter=16,["medium-electric-pole"]=10} do p.hub.insert{name=n,count=c} end rcon.print("filled")
