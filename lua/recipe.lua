-- what recipes ask for: recipe.lua of=a,b,c
local o={} for n in ARGS.kv.of:gmatch("[^,]+") do local r=prototypes.recipe[n] if r then local t={} for _,i in pairs(r.ingredients) do t[#t+1]=i.name.."="..i.amount end o[#o+1]=n.." "..table.concat(t," ").." -> "..r.products[1].amount.." in "..r.energy end end rcon.print(table.concat(o,"\n"))
