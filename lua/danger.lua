-- danger.lua X0,Y0,X1,Y1 N: more than N enemy units in the box: the ghosts and fetching orders inside are cancelled, so that no robot flies into the raid; says DANGER or CALM
local a={} for n in ARGS.words[1]:gmatch("-?%d+") do a[#a+1]=tonumber(n) end local s=game.surfaces.nauvis local box={{a[1],a[2]},{a[3],a[4]}}
local n=s.count_entities_filtered{force="enemy",type="unit",area=box} local g=0
if n>tonumber(ARGS.words[2]) then for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","item-request-proxy"},area=box}) do if not (e.type=="entity-ghost" and e.ghost_type=="electric-pole") then e.destroy() g=g+1 end end rcon.print("DANGER "..n.." enemies, "..g.." orders off") else rcon.print("CALM "..n.." ghosts "..s.count_entities_filtered{type="entity-ghost",area=box}) end
