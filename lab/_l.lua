local s=game.surfaces.nauvis local o={}
local pad=s.find_entities_filtered{name='cargo-landing-pad',force='player'}[1]
local lab=s.find_entities_filtered{name='requester-chest',position={181.5,-49.5},radius=.6}[1]
for k,e in pairs{pad=pad or false,lab=lab or false} do if e then
 local lp=e.get_logistic_sections and e.get_logistic_sections() local t={}
 if lp then for i,S in pairs(lp.sections) do for j,f in pairs(S.filters) do if f.value then t[#t+1]=i..':'..(f.value.name or '?')..'>='..tostring(f.min) end end end end
 o[#o+1]=k..' '..e.name..' '..e.position.x..','..e.position.y..' secs '..(lp and lp.sections_count or 'nil')..' '..table.concat(t,' ')..' inv '..serpent.line(e.get_inventory(1).get_contents()) end end
local P for _,q in pairs(game.forces.player.platforms) do P=q end
o[#o+1]=' hub '..serpent.line(P.hub.get_inventory(1).get_contents())..' state '..P.state..' at '..tostring(P.space_location and P.space_location.name)
for _,a in pairs(P.surface.find_entities_filtered{type={'assembling-machine','crusher','asteroid-collector','inserter'}}) do o[#o+1]=a.name..' '..a.position.x..','..a.position.y..' st'..(a.status or -1) end
local f=game.forces.player o[#o+1]=' research '..tostring(f.current_research and f.current_research.name)..' '..math.floor(f.research_progress*100) for _,t in pairs(f.research_queue) do o[#o+1]=t.name end
rcon.print(table.concat(o,'\n'))
