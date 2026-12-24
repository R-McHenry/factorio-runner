-- bench: which fluid sits at which connection
local s=game.surfaces.fulgora
for _,q in pairs{{'electromagnetic-plant','electrolyte'},{'electromagnetic-plant','superconductor'},{'electromagnetic-plant','supercapacitor'},{'electromagnetic-plant','electromagnetic-science-pack'},{'chemical-plant','thruster-fuel'},{'chemical-plant','thruster-oxidizer'}} do game.forces.player.recipes[q[2]].enabled=true
 local e=s.create_entity{name=q[1],position={-33,-75},force='player'} local ok,err=pcall(function() e.set_recipe(q[2]) end)
 local o={} for i=1,#e.fluidbox do local f=e.fluidbox.get_locked_fluid(i) local fl=e.fluidbox.get_filter(i) local c={} for _,k in pairs(e.fluidbox.get_pipe_connections(i)) do c[#c+1]=(k.position.x-e.position.x)..','..(k.position.y-e.position.y) end o[#o+1]=i..':'..tostring(f or (fl and fl.name))..'@'..table.concat(c,';') end rcon.print(q[2]..' '..tostring(ok)..' '..table.concat(o,'  ')) e.destroy() end
