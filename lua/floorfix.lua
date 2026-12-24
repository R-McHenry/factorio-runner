-- About one floor ghost in ten is never built by 2.1.28's hub (nor by revive), though the floor beside it stands and the hold has floor.
-- This lays those cells and takes one floor out of the hold for each: nothing is made for free. ARGS surface=platform-N
local s=game.surfaces[ARGS.kv.surface] local inv=s.platform.hub.get_inventory(defines.inventory.hub_main) local T="space-platform-foundation" local laid=0
for round=1,40 do local t={} local seen={}
 for _,g in pairs(s.find_entities_filtered{type="tile-ghost"}) do local x,y=math.floor(g.position.x),math.floor(g.position.y)
  if s.get_tile(x,y).name==T then g.destroy() elseif not seen[x..","..y] then
   for _,d in pairs{{1,0},{-1,0},{0,1},{0,-1}} do if s.get_tile(x+d[1],y+d[2]).name==T then seen[x..","..y]=true if inv.remove{name=T,count=1}==1 then t[#t+1]={name=T,position={x,y}} end break end end
  end end
 if #t==0 then break end s.set_tiles(t,true,false,true,true) laid=laid+#t end
rcon.print("floor laid and paid for: "..laid..", floor left in the hold "..inv.get_item_count(T))
