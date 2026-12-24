"""The stone account, in stone-equivalents: python challenge/stone.py FOLDER"""
import subprocess, sys
lua = """local F=game.forces.player local h for _,p in pairs(F.platforms) do h=h or p.hub end local s=h.surface local V={stone=1,["stone-brick"]=2,["electric-furnace"]=20,["oil-refinery"]=20,["stone-wall"]=10,rail=0.5,["stone-furnace"]=5}
local hold,built,o=0,0,{} local i=h.get_inventory(defines.inventory.hub_main) for n,v in pairs(V) do local c=i.get_item_count(n) hold=hold+c*v if c>0 then o[#o+1]=n.." "..c end end
for _,n in pairs{"electric-furnace","oil-refinery"} do built=built+V[n]*s.count_entities_filtered{name=n} end
local belt=0 for _,e in pairs(s.find_entities_filtered{type={"transport-belt","underground-belt"}}) do for k=1,e.get_max_transport_line_index() do for _,c in pairs(e.get_transport_line(k).get_contents()) do belt=belt+(V[c.name] or 0)*c.count end end end
local st=F.get_item_production_statistics(s) local pu,mi=st.get_input_count("production-science-pack"),st.get_input_count("military-science-pack")
rcon.print(string.format("stone: hold %d (%s), on belts %d, standing in furnaces and refineries %d, used up (packs, and what is inside machines) %d of 10000 | purple packs %d, military %d",hold,table.concat(o,", "),belt,built,10000-hold-built-belt,pu,mi))"""
open("/tmp/stone.lua", "w").write(lua)
print(subprocess.run(["python", "-m", "fk", "game", "--sim", "--folder", ".game/" + sys.argv[1], "--file", "/tmp/stone.lua"], capture_output=True, text=True).stdout)
