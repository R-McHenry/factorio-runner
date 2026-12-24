-- rockets each kind of ARGS NAME=COUNT takes, by weight, and slots
local all=0 local lift=1000*1000 for k,v in pairs(ARGS.kv) do local p=prototypes.item[k] if p then local n=math.floor(lift/p.weight) all=all+tonumber(v)*p.weight/lift rcon.print(k..' '..v..' per rocket '..n..' stack '..p.stack_size) end end rcon.print('rockets by weight alone '..all)
