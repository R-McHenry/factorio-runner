-- ghosts laid by hand, one a word: NAME@X,Y[/DIR][:RECIPE]; ARGS surface= ; a place that will not take one is named with what stands there. ` do=no` only looks.
local s,f=game.surfaces[ARGS.kv.surface or 'vulcanus'],game.forces.player local bad,n={},0
for _,w in ipairs(ARGS.words) do local e,x,y,d,r=w:match('^([%w-]+)@(-?[%d.]+),(-?[%d.]+)/?(%d*):?([%w-]*)$')
  local p={tonumber(x),tonumber(y)} d=tonumber(d) or 0
  if not s.can_place_entity{name=e,position=p,direction=d,force=f,build_check_type=defines.build_check_type.manual_ghost,forced=true} then local b=prototypes.entity[e].collision_box local c={} for _,q in pairs(s.find_entities_filtered{area={{p[1]+b.left_top.x,p[2]+b.left_top.y},{p[1]+b.right_bottom.x,p[2]+b.right_bottom.y}}}) do c[#c+1]=q.name end bad[#bad+1]=w..'['..table.concat(c,',')..'|'..s.get_tile(p[1],p[2]).name..']'
  elseif ARGS.kv['do']~='no' then for _,q in pairs(s.find_entities_filtered{area={{p[1]-2,p[2]-2},{p[1]+2,p[2]+2}},type='simple-entity'}) do q.order_deconstruction(f) end
    local g=s.create_entity{name='entity-ghost',inner_name=e,position=p,direction=d,force=f} if g then n=n+1 if r~='' then g.set_recipe(r) end end end end
rcon.print(n..' ghosts; refused '..table.concat(bad,' '))
