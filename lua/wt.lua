local o={} for n,c in pairs(ARGS.kv) do local p=prototypes.item[n] if p then o[#o+1]=n..' '..p.weight*c/1000 end end rcon.print(table.concat(o,', '))
