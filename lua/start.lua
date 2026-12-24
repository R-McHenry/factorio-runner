-- The start of run 25, space-only: `fk sim start --kickoff --kit challenge/lua/start.lua`. One platform over Nauvis with its hub, six cargo bays and
-- everything below in its hold. Nothing on the ground, and nothing ever comes up from it. Stone and what is made of stone: 10,000 raw stone in all.
local F=game.forces.player
local KIT={
 -- stone budget: 2,700 stone + 3,550 bricks (2 stone each) + 10 furnaces (10 bricks each) = 2700+7100+200 = 10,000
 {"stone",2700},{"stone-brick",3550},{"electric-furnace",10},
 -- what the first ship is built of
 {"space-platform-foundation",2500},{"transport-belt",520},{"underground-belt",4},{"inserter",80},{"long-handed-inserter",45},{"fast-inserter",24},{"bulk-inserter",2},
 {"medium-electric-pole",100},{"solar-panel",48},{"assembling-machine-1",10},{"crusher",7},{"asteroid-collector",18},{"lab",5},
 {"decider-combinator",7},{"arithmetic-combinator",2},{"constant-combinator",5},{"pipe",80},{"pipe-to-ground",24},
 -- a little to begin with; red circuits for the blue packs that cracking costs (no gas can be made before it) and for the first modules
 {"iron-plate",400},{"copper-plate",400},{"steel-plate",200},{"electronic-circuit",300},{"advanced-circuit",300},{"iron-gear-wheel",100}}
-- known from the start: what the standard kit knows, and the three technologies whose trigger can only happen on the ground
local KNOWN={"steam-power","electronics","oil-processing","space-platform","calcite-processing"}
-- recipes whose technologies want Gleba's packs or blue ones that cannot be made without them
local RECIPES={"ice-melting","coal-synthesis","advanced-metallic-asteroid-crushing","advanced-carbonic-asteroid-crushing","advanced-oxide-asteroid-crushing"}
local p=F.create_space_platform{name="Quarry",planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack()
local s,out=p.surface,{ok=true,failed={},short={}}
local t={} for x=-12,-5 do for y=-4,3 do t[#t+1]={name="space-platform-foundation",position={x,y}} end end for x=4,7 do for y=-4,3 do t[#t+1]={name="space-platform-foundation",position={x,y}} end end s.set_tiles(t)
for _,b in pairs{{-6,-2},{-6,2},{6,-2},{6,2},{-10,-2},{-10,2}} do if not s.create_entity{name="cargo-bay",position=b,force=F,raise_built=true} then out.failed[#out.failed+1]="bay "..b[1]..","..b[2] end end
local inv=p.hub.get_inventory(defines.inventory.hub_main)
for _,k in ipairs(KIT) do local n=inv.insert{name=k[1],count=k[2]} if n<k[2] then out.short[#out.short+1]=k[1]..":"..(k[2]-n) end end
for _,n in ipairs(KNOWN) do F.technologies[n].researched=true end
for _,n in ipairs(RECIPES) do F.recipes[n].enabled=true end
for _,q in pairs(game.players) do local c=q.character q.set_controller{type=defines.controllers.spectator} if c and c.valid then c.destroy() end end
out.ok=#out.failed==0 and #out.short==0 out.surface=s.name out.free=inv.count_empty_stacks() out.slots=#inv out.tick=game.tick
rcon.print(helpers.table_to_json(out))
