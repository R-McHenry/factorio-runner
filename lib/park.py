"""A train that stands at a loading or unloading stop with nowhere to go is given a temporary stop at a depot (as a player adds one by hand).
The parking interrupt is only looked at when a train leaves, so two trains could wait for each other's stops for ever."""
LUA="""local s=game.surfaces.nauvis local D=0 for _,e in pairs(s.find_entities_filtered{name='train-stop'}) do if e.backer_name=='Depot' and e.trains_count<(e.trains_limit or 1) and e.connected_rail then D=D+1 end end local o=''
for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if D>0 and #t.carriages==3 and t.state==defines.train_state.destination_full and not t.manual_mode then local S=t.get_schedule() local r=S.get_record{schedule_index=S.current}
 if r and r.station~='Depot' then local l=t.front_stock local at for _,e in pairs(s.find_entities_filtered{name='train-stop',position=l.position,radius=6}) do at=e.backer_name end if at and at~='Depot' then
 local i=S.add_record{station='Depot',temporary=true,wait_conditions={{type='time',compare_type='and',ticks=900}},index={schedule_index=S.current}} if i then S.go_to_station(i) D=D-1 o=o..(t.group or '')..' from '..at..'; ' end end end end end if o~='' then rcon.print('parked '..o) end"""
HALF="""local s=game.surfaces.nauvis local o='' for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if #t.carriages<3 and t.manual_mode then local p=t.front_stock.position
 for _,q in pairs(s.find_entities_filtered{type={'locomotive','cargo-wagon'},position=p,radius=22}) do if math.abs(q.position.y-p.y)<1.5 and q.train~=t and #q.train.carriages==3 then for _,c in pairs(t.carriages) do c.order_deconstruction('player') end
 for _,h in pairs(s.find_entities_filtered{name='entity-ghost',ghost_type={'locomotive','cargo-wagon'},position=p,radius=24}) do if math.abs(h.position.y-p.y)<1.5 then h.destroy() end end o=o..p.x..','..p.y..' ' break end end end end if o~='' then rcon.print('half-built train in the way, taken up at '..o) end"""
def park(g):
    """also: a train still being built whose platform another train has reached is taken up again (it jammed the main street at 61 h)"""
    h=g.lua(HALF).strip()
    if h: print(h, flush=True)
    return g.lua(LUA).strip()
if __name__=='__main__':
    from g import *; print(park(main()))
