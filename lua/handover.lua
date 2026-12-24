-- the spidertron gives COUNT of the robots in its trunk to a roboport within ten tiles, as a player's hand would: nothing is made. ARGS surface=S x=X y=Y item=NAME count=N
local k=ARGS.kv local s=game.surfaces[k.surface] local r=s.find_entities_filtered{name='roboport',position={k.x+0,k.y+0},radius=2.5}[1] local e=s.find_entities_filtered{name='spidertron',position={k.x+0,k.y+0},radius=12}[1]
if not r or not e then rcon.print('no port or no spider there') return end
local t=e.get_inventory(defines.inventory.spider_trunk) local have=t.get_item_count(k.item) local n=math.min(have,tonumber(k.count)) if n<1 then rcon.print('the trunk holds no '..k.item) return end
local got=r.get_inventory(defines.inventory.roboport_robot).insert{name=k.item,count=n} if got>0 then t.remove{name=k.item,count=got} end rcon.print(got..' '..k.item..' handed over; '..t.get_item_count(k.item)..' left in the trunk')
