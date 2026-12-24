-- orders robots will never catch up with, taken back (a player clears them in the machine's window)
local n=0 for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{name='item-request-proxy'}) do local c=0 for _,x in pairs(p.item_requests) do c=c+x.count end if c>150 then p.destroy() n=n+1 end end rcon.print('taken back '..n)
