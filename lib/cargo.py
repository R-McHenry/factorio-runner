"""Robots put things in the ready rocket's hold: cargo.py ITEM N ...   (an item request on the silo, as a player's hand on its cargo slots)"""
from cluster import *; from g import *; import sys
def load(g, items):
    t=','.join(f"{{'{n}',{k}}}" for n,k in items)
    return g.lua("""local s=game.surfaces.nauvis local e=s.find_entities_filtered{name='rocket-silo'}[1] if e.item_request_proxy then e.item_request_proxy.destroy() end local M={} local slot=0
 for _,q in pairs{%s} do local st=prototypes.item[q[1]].stack_size local L={} local k=q[2] while k>0 do L[#L+1]={inventory=defines.inventory.rocket_silo_attached_cargo_unit,stack=slot,count=math.min(st,k)} slot=slot+1 k=k-st end M[#M+1]={id={name=q[1]},items={in_inventory=L}} end
 local p=s.create_entity{name='item-request-proxy',position=e.position,force='player',target=e,modules=M} rcon.print('asked '..tostring(p~=nil))"""%t).strip()
def hold(g): return g.lua("local e=game.surfaces.nauvis.find_entities_filtered{name='rocket-silo'}[1] local c=e.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) local r=e.get_inventory(defines.inventory.rocket_silo_rocket) rcon.print('status '..e.rocket_silo_status..' cargo '..(c and serpent.line(c.get_contents()) or 'none')..' rocket '..(r and serpent.line(r.get_contents()) or 'none')..' waiting '..tostring(e.item_request_proxy~=nil))").strip()
LAUNCH="""local s=game.surfaces.nauvis local e=s.find_entities_filtered{name='rocket-silo'}[1] local p for _,q in pairs(game.forces.player.platforms) do p=q end
 if e.rocket_silo_status~=defines.rocket_silo_status.rocket_ready then rcon.print('rocket not ready '..e.rocket_silo_status) return end
 local ok,r=pcall(function() return e.launch_rocket({type=defines.cargo_destination.station,station=p.hub}) end) rcon.print('launch '..tostring(ok)..' '..tostring(r))"""
def launch(g): return g.lua(LAUNCH).strip()
if __name__=='__main__':
    g=main(); a=sys.argv[1:]
    if a==['launch']: print(launch(g)); a=[]
    if a: print(load(g,[(n,int(k)) for n,k in zip(a[::2],a[1::2])]))
    print(hold(g))
