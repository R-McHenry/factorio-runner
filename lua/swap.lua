-- swap X Y RECIPE: a machine's recipe changed by hand; what comes out goes into the new recipe's slots where it fits and the rest into the nearest chest with room. Nothing made, nothing lost: it reports any left over.
local w=ARGS.words local s=game.surfaces.nauvis local e=s.find_entities_filtered{type="assembling-machine",position={tonumber(w[1]),tonumber(w[2])},radius=1}[1]
local out=e.set_recipe(w[3]) or {} local o={}
local ch=s.find_entities_filtered{name={"passive-provider-chest","storage-chest"},position=e.position,radius=40} table.sort(ch,function(a,b) local function d(c) return (c.position.x-e.position.x)^2+(c.position.y-e.position.y)^2 end return d(a)<d(b) end)
for _,i in pairs(out) do local left=i.count local n=e.insert{name=i.name,count=left} left=left-n local where="machine "..n for _,c in ipairs(ch) do if left<=0 then break end local k=c.insert{name=i.name,count=left} left=left-k if k>0 then where=where.." chest "..k end end o[#o+1]=i.name.." "..i.count.." -> "..where.." left "..left end
local b=e.get_control_behavior() rcon.print(table.concat(o,"; ")) rcon.print(serpent.line(b and {b.circuit_condition,b.logistic_condition}))
