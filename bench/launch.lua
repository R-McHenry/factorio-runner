local s=game.surfaces[1] local f=game.forces.player f.research_all_technologies() s.request_to_generate_chunks({0,0},4) s.force_generate_chunk_requests()
for _,e in pairs(s.find_entities_filtered{area={{-60,-60},{60,60}}}) do if e.valid and e.type~="character" and e.type~="cargo-pod" then e.destroy() end end
local t={} for x=-60,60 do for y=-60,60 do t[#t+1]={name="concrete",position={x,y}} end end s.set_tiles(t)
s.create_entity{name="electric-energy-interface",position={0,14},force=f} s.create_entity{name="substation",position={0,8},force=f} s.create_entity{name="substation",position={16,8},force=f}  s.create_entity{name="substation",position={0,-8},force=f}
local a=s.create_entity{name="rocket-silo",position={-10.5,0.5},force=f,recipe="rocket-part"} a.send_to_orbit_automatically=true a.rocket_parts=99
local m=a.get_inventory(defines.inventory.crafter_input) m.insert{name="processing-unit",count=20} m.insert{name="low-density-structure",count=20} m.insert{name="rocket-fuel",count=20}
local c=s.create_entity{name="steel-chest",position={-7.5,6.5},force=f} c.insert{name="satellite",count=3}
s.create_entity{name="fast-inserter",position={-7.5,5.5},direction=defines.direction.south,force=f}
if ARGS.words[1]=="pad" then s.create_entity{name="cargo-landing-pad",position={18,0},force=f} end
rcon.print("ok "..tostring(a.electric_buffer_size))
