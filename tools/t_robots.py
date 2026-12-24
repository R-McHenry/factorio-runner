"""The robot works on a save of the main run, given ready built (a free bench): do the fluids go where they should?"""
from g import G
from robots import *
g = G("rob", save="p28")
g.lua("for _,t in pairs{'lubricant','electric-engine','robotics','battery','advanced-oil-processing','sulfur-processing','construction-robotics'} do game.forces.player.technologies[t].researched=true end rcon.print(1)")
c = works()
c.copper("polee", c.add("jack", M, 8, -10))
print(g.lay(encode(c.page("works")), 0, 0, ghosts=False), len(c.ents), g.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{type='entity-ghost'})"))
g.lua("local q=game.surfaces.nauvis.find_entity('requester-chest',{-4.5,-9.5}) for n,k in pairs{['sulfur']=50,['iron-plate']=50,['copper-plate']=50,['engine-unit']=40,['electronic-circuit']=80} do q.insert{name=n,count=k} end rcon.print(1)")
for i in range(5):
    g.run(1)
    print(g.lua("""local S=game.surfaces.nauvis local n={} for k,v in pairs(defines.entity_status) do n[v]=k end local o={} for _,e in pairs(S.find_entities_filtered{area={{-9,-24},{10,-3}},type={'storage-tank','assembling-machine','furnace'}}) do
      local f={} for k,v in pairs(e.get_fluid_contents()) do f[#f+1]=k..math.floor(v) end o[#o+1]=e.name..(e.type=='assembling-machine' and ' '..n[e.status]..' '..e.products_finished or '')..' '..table.concat(f,' ') end
      for _,e in pairs(S.find_entities_filtered{name='passive-provider-chest',area={{-9,-24},{10,-3}}}) do o[#o+1]=serpent.line(e.get_inventory(1).get_contents()) end rcon.print(table.concat(o,'\\n'))"""), "\n")
