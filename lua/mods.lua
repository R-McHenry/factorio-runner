-- modules asked for by the robots' own request, as a player drops them on a machine: item=efficiency-module of=electric-furnace,electric-mining-drill  as far as the stock goes; dead drills are passed over
local s=game.surfaces[ARGS.kv.surface or 'nauvis'] local net=s.find_logistic_network_by_position(ARGS.kv.at and {tonumber(ARGS.kv.at:match('^[^,]+')),tonumber(ARGS.kv.at:match(',(.+)'))} or {30,-3},'player') local it=ARGS.kv.item local left=net.get_item_count(it) local asked=0
for _,q in pairs(s.find_entities_filtered{type='item-request-proxy'}) do for _,i in pairs(q.item_requests) do if i.name==it then left=left-i.count end end end
local rec={} for n in (ARGS.kv.rec or ''):gmatch('[^,]+') do rec[n]=true end
local names={} for n in ARGS.kv.of:gmatch('[^,]+') do names[#names+1]=n end
for _,n in ipairs(names) do for _,e in pairs(s.find_entities_filtered{name=n,force='player'}) do local v=e.get_module_inventory() local free=v.count_empty_stacks()
 local okr=not ARGS.kv.rec if not okr then local q=e.get_recipe() okr=q and rec[q.name] end if okr and free>0 and left>=free+(tonumber(ARGS.kv.keep) or 0) and e.status~=defines.entity_status.no_minable_resources and s.find_logistic_network_by_position(e.position,'player') and #s.find_entities_filtered{type='item-request-proxy',position=e.position,radius=.6}==0 then
  local at={} for i=1,#v do if not v[i].valid_for_read then at[#at+1]={inventory=v.index,stack=i-1} end end
  s.create_entity{name='item-request-proxy',position=e.position,force='player',target=e,modules={{id={name=it,quality='normal'},items={in_inventory=at}}}} left=left-free asked=asked+free end end end
rcon.print('asked '..asked..' '..it..', left '..left)
