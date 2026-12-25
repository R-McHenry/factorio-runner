-- one ship to and fro: ARGS name=N a=SAFE b=FAR full=ROUNDS low=ROUNDS unless=ITEM after=SHIP:ITEM ITEM=LEAST...
-- at a it leaves with FULL rounds and what ARGS ask, once (unless), and once the ship named in after is back at a with its ITEM;
-- at b ice comes first (its water is the fuel), then what the hub asks for; it leaves when all is aboard or the rounds fall to LOW, but never with tanks half empty
local kv=ARGS.kv local ps={} for _,p in pairs(game.forces.player.platforms) do ps[p.name]=p end
local p=ps[kv.name] if not p or not p.hub then rcon.print('no '..kv.name) return end
local function inv(q) return q.hub.get_inventory(defines.inventory.hub_main) end local function at(q) return q.space_location and q.space_location.name end
local here,h=at(p),inv(p) local m=h.get_item_count('firearm-magazine') local ice=h.get_item_count('ice')
local fuel=0 for _,t in pairs(p.surface.find_entities_filtered{type='thruster'}) do local f=t.get_fluid(1) fuel=f and f.amount or 0 end
local function go(to) p.schedule={current=1,records={{station=to}}} p.paused=false rcon.print(kv.name..' leaves '..here..' for '..to..' with '..m..' rounds, fuel '..math.floor(fuel)) end
if here==kv.a then local miss={} if m<tonumber(kv.full) then miss[1]='rounds '..m end for k,v in pairs(kv) do if prototypes.item[k] and h.get_item_count(k)<tonumber(v) then miss[#miss+1]=k..' '..h.get_item_count(k) end end
 if kv.unless and h.get_item_count(kv.unless)>0 then miss[#miss+1]='has been' end
 if kv.after then local s,i=kv.after:match('([^:]+):(.+)') if at(ps[s])~=kv.a or inv(ps[s]).get_item_count(i)==0 then miss[#miss+1]='after '..s end end
 if #miss==0 then go(kv.b) else rcon.print(table.concat(miss,', ')) end
elseif here==kv.b then local L=p.hub.get_logistic_sections() local iced for _,s in pairs(L.sections) do if s.group=='ice-'..kv.name then iced=s end end
 if not iced then iced=L.add_section('ice-'..kv.name) iced.set_slot(1,{value={type='item',name='ice',quality='normal',comparator='='},min=150,import_from=kv.b,minimum_delivery_count=50}) end
 local ready=ice>=60 or fuel>=950 local miss={} for _,s in pairs(L.sections) do if s.group=='ask-'..kv.name then s.active=ready for _,f in pairs(s.filters) do if f.value and h.get_item_count(f.value.name)<f.min then miss[#miss+1]=f.value.name end end end end
 if kv.queue then local q=storage.lq and storage.lq[kv.queue] if not q or q.left~=0 or game.tick-(q.done or 0)<7200 then miss[#miss+1]='the queue' if q and q.left==0 and not q.done then q.done=game.tick end end end
 if (#miss==0 or m<tonumber(kv.low)) and fuel>=850 and ice>=20 then go(kv.a) end rcon.print('rounds '..m..' ice '..ice..' fuel '..math.floor(fuel)..' lacks '..table.concat(miss,' ')) else rcon.print('under way, rounds '..m..' fuel '..math.floor(fuel)) end
