"""bench (free): the landing as the real run will do it, the ship's cargo put into a hub over Vulcanus by script."""
import sys, importlib; sys.path[:0]=['challenge/lib','challenge']
L=importlib.import_module('58_landing'); from vulcan import *
g=Game('space'); g.studies=False; know(g); c=L.cargo(g)
g.lua("F.research_all_technologies() for _,p in pairs(F.platforms) do p.destroy(0) end local s=game.surfaces.vulcanus for _,e in pairs(s.find_entities_filtered{force=F}) do e.destroy() end for _,e in pairs(s.find_entities_filtered{type='entity-ghost'}) do e.destroy() end"); g.run(2)
# fresh ground where earlier benches cleared the rocks
g.lua("local s=game.surfaces.vulcanus for x=-3,4 do for y=-4,1 do s.delete_chunk{x,y} end end"); g.run(2); g.lua("local s=game.surfaces.vulcanus s.request_to_generate_chunks({20,-60},6) s.force_generate_chunk_requests()")
g.lua("local p=F.create_space_platform{name='Ship',planet='vulcanus',starter_pack='space-platform-starter-pack'} p.apply_starter_pack() p.paused=true"); g.run(2)
print(g.lua("for _,p in pairs(F.platforms) do local v=p.hub.get_inventory(1) for _,e in pairs(S.find_entities_filtered{name='spidertron'}) do for _,k in pairs{'spider_trunk','spider_trash','spider_ammo'} do e.get_inventory(defines.inventory[k]).clear() end e.mine{inventory=v,force=true} end if v.get_item_count('spidertron')==0 then v.insert{name='spidertron'} local q=v.find_item_stack('spidertron') local gr=q.create_grid() for _,k in pairs{'fission-reactor-equipment','personal-roboport-equipment','personal-roboport-equipment'} do local e=gr.put{name=k} if e then e.energy=e.max_energy end end end "+" ".join(f"v.insert{{name='{k}',count={n}}}" for k,n in c.items())+" rcon.print(v.count_empty_stacks()..' '..p.space_location.name) end"))
g.lua("for _,t in pairs{'tungsten-carbide','calcite-processing','foundry','big-mining-drill','tungsten-steel','metallurgic-science-pack'} do F.technologies[t].researched=false end")
