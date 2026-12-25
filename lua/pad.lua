-- The landing pad, a player's hand: its ghost on the free ground nearest X,Y, and once it stands its standing order for space packs; then packs to the labs by robots.
--   pad.lua at=X,Y [n=200] [per=10]
local kv,F,s=ARGS.kv,game.forces.player,game.surfaces.nauvis local X,Y=kv.at:match("(-?%d+),(-?%d+)")
local p=s.find_entities_filtered{name="cargo-landing-pad",force=F}[1]
if not p then local g=s.find_entities_filtered{ghost_name="cargo-landing-pad"}[1] if g then rcon.print("L waits at "..g.position.x..","..g.position.y) return end
  local best,bd for x=X-20,X+20 do for y=Y-20,Y+20 do local d=(x-X)^2+(y-Y)^2 if (not bd or d<bd) and s.can_place_entity{name="cargo-landing-pad",position={x,y},force=F,build_check_type=defines.build_check_type.manual} and s.count_entities_filtered{name="entity-ghost",area={{x-4,y-4},{x+4,y+4}}}==0 then best,bd={x,y},d end end end
  if not best then rcon.print("L no ground") return end s.create_entity{name="entity-ghost",inner_name="cargo-landing-pad",position=best,force=F} rcon.print("L ghost at "..best[1]..","..best[2]) return end
local pt=p.get_logistic_point(defines.logistic_member_index.cargo_landing_pad_requester) local sec for _,q in pairs(pt.sections) do if q.type==defines.logistic_section_type.manual_controlled then sec=q end end sec=sec or pt.add_section()
if sec then sec.set_slot(1,{value={type="item",name="space-science-pack",quality="normal",comparator="="},min=tonumber(kv.n or 200),import_from="nauvis"}) end
local have=p.get_inventory(defines.inventory.cargo_landing_pad_main).get_item_count("space-science-pack") local n,held=0,0 local per=tonumber(kv.per or 10) local left=have
for _,l in pairs(s.find_entities_filtered{name="lab",force=F}) do local c=l.get_item_count("space-science-pack") held=held+c if c<per/2 and left>=per and not l.item_request_proxy then local slot for i,nm in ipairs(l.prototype.lab_inputs) do if nm=="space-science-pack" then slot=i-1 end end
  s.create_entity{name="item-request-proxy",position=l.position,force=F,target=l,modules={{id={name="space-science-pack"},items={in_inventory={{inventory=defines.inventory.lab_input,stack=slot,count=per-c}}}}}} left=left-per n=n+1 end end
rcon.print("L pad holds "..have.." labs hold "..held.." asked for "..n)
