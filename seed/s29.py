"""Black start.  The reactor stopped with fifty spent cells in it (nothing took them out).  The wires round the kit's solar panels are cut
so that they feed one roboport and the reactor's hands alone; robots put a hand and a chest for spent cells; then the wires go back."""
from cluster import *; from g import *
CUT=[((3.5,9.5),(8.5,11.5)),((3.5,11.5),(8.5,11.5)),((10.5,19.5),(7.5,27.5)),((21.5,17.5),(21.5,24.5))]
def wires(g, on):
    t=','.join('{{%s,%s},{%s,%s}}'%(*a,*b) for a,b in CUT)
    return g.lua("local s=game.surfaces.nauvis for _,c in pairs{%s} do local a=s.find_entities_filtered{type='electric-pole',position=c[1]}[1].get_wire_connector(5,true) local b=s.find_entities_filtered{type='electric-pole',position=c[2]}[1].get_wire_connector(5,true) rcon.print(tostring(a.%s(b))) end"%(t,'connect_to' if on else 'disconnect_from'))
ST="""local s=game.surfaces.nauvis for _,p in pairs{{8,8},{8,40}} do local e=s.find_entities_filtered{name='roboport',position=p,radius=1}[1] local n=e.logistic_network rcon.print(math.floor(e.energy/1e6)..' MJ con '..(n and n.available_construction_robots..'/'..n.all_construction_robots..' '..serpent.line(n.get_contents()):sub(1,400) or 'no net')) end local r=s.find_entities_filtered{name='nuclear-reactor'}[1] rcon.print('T '..r.temperature..' status '..r.status..' spent '..r.get_inventory(defines.inventory.burnt_result).get_item_count())"""
if __name__=='__main__':
    g=main(); print(wires(g,False)); L=Layout(); L.at('inserter',27,12,d=E); L.at('iron-chest',26,12); print(L.paste(g))
    for i in range(4): run(g,3); print(g.lua(ST))
