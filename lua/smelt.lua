-- Turns a steel furnace into a brick furnace. ARGS n=how many  bricks=limit  stone=what the south ring carries   (or steel=1: back again)   modules=NAME: two of these go into each
local s,n=game.surfaces["platform-1"],0
for _,e in pairs(s.find_entities_filtered{type="inserter"}) do local f=e.get_filter(1) local t=e.drop_target
 if t and t.type=="furnace" and f and ((f.name.name or f.name)==(ARGS.kv.steel and "stone" or "iron-plate")) and n<tonumber(ARGS.kv.n) then n=n+1
  e.set_filter(1,ARGS.kv.steel and "iron-plate" or "stone") local c=t.get_or_create_control_behavior()
  c.circuit_condition=ARGS.kv.steel and {first_signal={type="item",name="steel-plate"},comparator="<",constant=300} or {first_signal={type="item",name="stone-brick"},comparator="<",constant=tonumber(ARGS.kv.bricks)}
  if ARGS.kv.modules then local id=defines.inventory.crafter_modules local at,out={},{} local inv=t.get_module_inventory() for i=1,#inv do at[i]={inventory=id,stack=i-1} if inv[i].valid_for_read then out[#out+1]={id={name=inv[i].name},items={in_inventory={{inventory=id,stack=i-1}}}} end end
   s.create_entity{name="item-request-proxy",target=t,position=t.position,force="player",modules={{id={name=ARGS.kv.modules},items={in_inventory=at}}},removal_plan=#out>0 and out or nil} end end end
rcon.print("furnaces changed "..n)
