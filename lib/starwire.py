"""Hub and the overboard hand on one green wire: ore goes overboard only while the hub holds more than 400 (wired by build command, as by hand)."""
import sys; sys.path[:0]=['challenge/lib','challenge','.']
LUA="""local p for _,q in pairs(game.forces.player.platforms) do if not p or q.index>p.index then p=q end end local s=p.surface local i=s.find_entities_filtered{type='inserter',position={-4.5,3.5}}[1] if not i or not p.hub then rcon.print('no hand yet') return end
local C=defines.wire_connector_id local a=i.get_wire_connector(C.circuit_green,true) local h=p.hub.get_wire_connector(C.circuit_green,true) local ok=a.connect_to(h,false)
local b=i.get_or_create_control_behavior() b.circuit_enable_disable=true b.circuit_condition={first_signal={type='item',name='iron-ore'},comparator='>',constant=400}
local hb=p.hub.get_or_create_control_behavior() if hb then pcall(function() hb.read_contents=true end) end rcon.print('wired '..tostring(ok)..' '..tostring(hb and hb.read_contents))"""
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='bench':
        from bench import lab; g=lab()
    else:
        from g import main; g=main()
    print(g.lua(LUA))
