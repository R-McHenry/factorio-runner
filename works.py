"""The blue works (blue.fk) hangs on the line: the northern depot track becomes its copper Drop, the smelter's plate belt feeds its iron."""
from town1 import *
def hook():
    S = Sheet2(); station(S, N["depot"][1], "copper-plate", "drop", keep=1)
    S.belt((132, 11), (133, 11), (133, 7)); S.belt((153, 7), (153, 3)); S._one("transport-belt", 153, 3, 12)
    return S
PLATES = (153, 8, 0)                                       # a splitter into the plate belt on its way to Load
def join(r, *pairs):
    """Copper wire by hand between two poles already standing, each named by a point near it."""
    for a, b in pairs:
        r.say("wire", r.lua(f"""local S=game.surfaces.nauvis local function p(x,y) local b,d for _,e in pairs(S.find_entities_filtered{{type='electric-pole',position={{x,y}},radius=9,force='player'}}) do local q=(e.position.x-x)^2+(e.position.y-y)^2 if not d or q<d then b,d=e,q end end return b end
local a,b=p({a[0]},{a[1]}),p({b[0]},{b[1]}) if not (a and b) then rcon.print('no pole') return end
local k=defines.wire_connector_id.pole_copper rcon.print(a.name..serpent.line(a.position)..' '..b.name..serpent.line(b.position)..' '..tostring(a.get_wire_connector(k,true).connect_to(b.get_wire_connector(k,true))))"""))
if __name__ == "__main__": S = hook(); print(clashes(S)); print(S.bill())
