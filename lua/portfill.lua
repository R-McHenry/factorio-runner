-- robots lying in a network's chests go into one of its roboports, as a hand would carry them: nothing is made. ARGS surface=S x=X y=Y (the port) item=NAME count=N
local k=ARGS.kv local r=game.surfaces[k.surface].find_entities_filtered{name='roboport',position={k.x+0,k.y+0},radius=2.5}[1] if not r then rcon.print('no port') return end
local net=r.logistic_network local n=net.remove_item{name=k.item,count=math.min(tonumber(k.count),net.get_item_count(k.item))} local got=n>0 and r.get_inventory(defines.inventory.roboport_robot).insert{name=k.item,count=n} or 0
if got<n then net.insert{name=k.item,count=n-got} end rcon.print(got..' '..k.item..' into the port')
