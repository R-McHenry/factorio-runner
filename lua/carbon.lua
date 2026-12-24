-- the pad of SURFACE asks for carbon only as far as the ships overhead can spare it: what lies there, and what each has beyond KEEP. ARGS surface=S keep=150 most=1500
local k=ARGS.kv local p=game.surfaces[k.surface].find_entities_filtered{name='cargo-landing-pad'}[1] if not p then return end local have=p.logistic_network and p.logistic_network.get_item_count('carbon') or 0 local spare=0
for _,q in pairs(game.forces.player.platforms) do if q.hub and q.space_location and q.space_location.name==k.surface then spare=spare+math.max(0,q.hub.get_inventory(defines.inventory.hub_main).get_item_count('carbon')-tonumber(k.keep)) end end
local L=p.get_logistic_sections() local sec for _,s in pairs(L.sections) do if s.group=='carbon-'..k.surface then sec=s end end sec=sec or L.add_section('carbon-'..k.surface)
local inpad=p.get_inventory(defines.inventory.cargo_landing_pad_main).get_item_count('carbon') local ask=spare>=50 and math.min(tonumber(k.most),inpad+spare) or 0
sec.set_slot(1,{value={type='item',name='carbon',quality='normal',comparator='='},min=ask}) if spare>0 then rcon.print('carbon there '..have..', to spare '..spare..', asked '..ask) end
