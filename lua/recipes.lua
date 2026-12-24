-- ARGS words: recipe names -> ingredients, products, seconds, category
for _,n in pairs(ARGS.words) do local r=prototypes.recipe[n] if r then local a,b={},{} for _,i in pairs(r.ingredients) do a[#a+1]=i.name..' '..i.amount end for _,i in pairs(r.products) do b[#b+1]=i.name..' '..(i.amount or '?') end
rcon.print(n..': '..table.concat(a,', ')..' -> '..table.concat(b,', ')..' '..r.energy..'s '..r.category) end end
