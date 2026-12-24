local P for _,q in pairs(game.forces.player.platforms) do P=q end local f=game.forces.player local o={}
for _,a in pairs(P.surface.find_entities_filtered{name='crusher'}) do local n=a.position.x<0 and 'carbonic-asteroid-crushing' or 'oxide-asteroid-crushing' o[#o+1]=n..' en '..tostring(f.recipes[n].enabled) if f.recipes[n].enabled then a.set_recipe(n) end o[#o+1]=tostring(a.get_recipe() and a.get_recipe().name) end
local s=game.surfaces.nauvis
local pad=s.find_entities_filtered{name='cargo-landing-pad',force='player'}[1] local lab=s.find_entities_filtered{name='requester-chest',position={181.5,-49.5},radius=.6}[1]
local function ask(e,slot,n) local lp=e.get_logistic_sections() local S=lp.sections[1] or lp.add_section() local v={value={type='item',name='space-science-pack',quality='normal'},min=n} if e.name=='cargo-landing-pad' then v.import_from='nauvis' end S.set_slot(slot,v) o[#o+1]=e.name..' asks '..serpent.line(S.get_slot(slot)) end
ask(pad,1,400) ask(lab,5,60)
rcon.print(table.concat(o,'\n'))
