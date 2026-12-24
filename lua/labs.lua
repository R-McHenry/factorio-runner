-- the labs of a surface: [on=SURFACE] status and packs held; the chests that feed them; the research
local s=game.surfaces[ARGS.kv.on or "vulcanus"] local N,t={},{} for k,v in pairs(defines.entity_status) do N[v]=k end local h={}
for _,l in pairs(s.find_entities_filtered{name="lab"}) do t[N[l.status]]=(t[N[l.status]] or 0)+1 for _,x in pairs(l.get_inventory(defines.inventory.lab_input).get_contents()) do h[x.name]=(h[x.name] or 0)+x.count end end
local f=game.forces.player rcon.print("labs "..serpent.line(t).." hold "..serpent.line(h).." research "..(f.current_research and f.current_research.name or "none").." "..string.format("%.2f",f.research_progress).." queue "..#f.research_queue)
