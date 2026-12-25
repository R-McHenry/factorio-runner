for _,w in ipairs(ARGS.words) do local n,c=w:match('(.+)=(%d+)') local p=prototypes.item[n] rcon.print(n..' '..c..' x '..p.weight/1000 ..' = '..p.weight/1000*c) end
