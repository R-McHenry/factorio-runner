-- Turns a steel furnace into a brick furnace. ARGS n=how many  bricks=limit  stone=what the south ring carries   (or steel=1: back again)
local s,n=game.surfaces["platform-1"],0
for _,e in pairs(s.find_entities_filtered{type="inserter"}) do local f=e.get_filter(1) local t=e.drop_target
 if t and t.type=="furnace" and f and ((f.name.name or f.name)==(ARGS.kv.steel and "stone" or "iron-plate")) and n<tonumber(ARGS.kv.n) then n=n+1
  e.set_filter(1,ARGS.kv.steel and "iron-plate" or "stone") local c=t.get_or_create_control_behavior()
  c.circuit_condition=ARGS.kv.steel and {first_signal={type="item",name="steel-plate"},comparator="<",constant=300} or {first_signal={type="item",name="stone-brick"},comparator="<",constant=tonumber(ARGS.kv.bricks)} end end
rcon.print("furnaces changed "..n)
