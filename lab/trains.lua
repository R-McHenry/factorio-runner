local s=game.surfaces.nauvis
local o={}
local c={} for _,e in pairs(s.find_entities_filtered{name="entity-ghost"}) do local k=e.ghost_name c[k]=(c[k] or 0)+1 end o[#o+1]="ghosts "..serpent.line(c)
c={} for _,e in pairs(s.find_entities_filtered{type={"straight-rail","curved-rail-a","curved-rail-b","half-diagonal-rail","rail-signal","rail-chain-signal","radar","inserter","arithmetic-combinator"}}) do c[e.name]=(c[e.name] or 0)+1 end o[#o+1]=serpent.line(c)
for _,t in pairs(s.find_entities_filtered{type="train-stop"}) do local b=t.get_control_behavior()
 o[#o+1]=string.format("%s %g,%g d%d rail=%s limit=%s count=%s",t.backer_name,t.position.x,t.position.y,t.direction,tostring(t.connected_rail~=nil),tostring(t.trains_limit),t.trains_count) end
for _,l in pairs(s.find_entities_filtered{name="locomotive"}) do local t=l.train
 local st="?" for k,v in pairs(defines.train_state) do if v==t.state then st=k end end
 local sch=t.get_schedule()
 o[#o+1]=string.format("train %d %g,%g %s speed %.2f fuel %d group %s rec %d intr %d cargo %s to %s",t.id,l.position.x,l.position.y,st,t.speed,l.get_fuel_inventory().get_item_count(),t.group or "-",sch.get_record_count(),sch.interrupt_count or -1,serpent.line(t.get_contents()),t.path_end_stop and t.path_end_stop.backer_name or "-") end
local bad=0 for _,g in pairs(s.find_entities_filtered{type={"rail-signal","rail-chain-signal"}}) do if #g.get_connected_rails()==0 then bad=bad+1 o[#o+1]="loose signal "..g.position.x..","..g.position.y end end
local sp=0 for _,l in pairs(s.find_entities_filtered{type="straight-rail"}) do sp=sp+1 end
for _,c in pairs(s.find_entities_filtered{type="train-stop"}) do local n=0 local it={} for _,h in pairs(s.find_entities_filtered{name="steel-chest",area=(c.direction%8==4) and {{c.position.x-26,c.position.y-1.6},{c.position.x+26,c.position.y+1.6}} or {{c.position.x-1.6,c.position.y-26},{c.position.x+1.6,c.position.y+26}}}) do for _,q in pairs(h.get_inventory(1).get_contents()) do it[q.name]=(it[q.name] or 0)+q.count end end o[#o+1]=c.backer_name.." chests "..serpent.line(it) end
rcon.print(table.concat(o,"\n"))
