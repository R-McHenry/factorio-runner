"""The blue works (blue.fk) hangs on the line: the northern depot track becomes its copper Drop, the smelter's plate belt feeds its iron."""
from town1 import *
def hook():
    S = Sheet2(); station(S, N["depot"][1], "copper-plate", "drop", keep=1.75)
    S.belt((132, 11), (133, 11), (133, 7)); S.belt((153, 7), (153, 3)); S._one("transport-belt", 153, 3, 12)
    for y in (-4, -12): S.tile("inserter", 90, y, 4); S.tile("passive-provider-chest", 89, y, bar=9)      # gears and pipes for the robots
    S.chain(MP, [(94, -10), (90, -7)])
    for x in (121, 122, 123): S.tile("fast-inserter", x, 2, 8); S.tile("storage-chest", x, 1)      # plates off the works' belts for the robots: home's own iron is mined out
    S.tile("fast-inserter", 122, 5, 0); S.tile("passive-provider-chest", 122, 6, bar=20)
    S.tile("fast-inserter", 52, 52, 0); S.tile("passive-provider-chest", 52, 53)                       # coal
    k = S.chain(MP, [(137, 14), (130, 14), (129, 8), (124, 2), (118, -3), (113, -4)]); S.wire(k[0], S.put(BIG, 137, 23))   # power, up to a pole of the works
    return S
PLATES = (153, 8, 0)                                       # a splitter into the plate belt on its way to Load
def second_row(S):
    """Sixteen more drills north of the first row; the two belts meet in a splitter, so the stop's belt runs full."""
    mine(S, 277, -59, 4); S.belt((304, -59), (249, -59), (249, -46)); k = min((k for k in S.e if k[0] == MP and k[2] == -59.5), key=lambda k: k[1])
    S.wire(k, S.put(MP, 276.5, -50.5)); S.splitter(249, -45, 8)
    for k in [k for k in S.e if k[0] == "inserter" and k[1] == 240.5 and -47 < k[2] < -23]: S.e[("fast-inserter",) + k[1:]] = S.e.pop(k)      # the loading hands were made faster
    return S
def town_now(row2=[False]):
    """Town 1 as it stands once the works hangs on it: this, not the first drawing, is what gets mended."""
    S = whole(); stop = next(k for k in S.e if k[0] == "train-stop" and abs(k[1] - 111) < 1 and abs(k[2] - 15) < 1); S.e.pop(stop)
    S.wires = [w for w in S.wires if stop not in (w[0], w[2])]; S.merge(hook()); S.splitter(*PLATES); S.splitter(200, 57, 4)
    return second_row(S) if row2[0] else S
def join(r, *pairs):
    """Copper wire by hand between two poles already standing, each named by a point near it."""
    for a, b in pairs:
        r.say("wire", r.lua(f"""local S=game.surfaces.nauvis local function p(x,y) local b,d for _,e in pairs(S.find_entities_filtered{{type='electric-pole',position={{x,y}},radius=9,force='player'}}) do local q=(e.position.x-x)^2+(e.position.y-y)^2 if not d or q<d then b,d=e,q end end return b end
local a,b=p({a[0]},{a[1]}),p({b[0]},{b[1]}) if not (a and b) then rcon.print('no pole') return end
local k=defines.wire_connector_id.pole_copper rcon.print(a.name..serpent.line(a.position)..' '..b.name..serpent.line(b.position)..' '..tostring(a.get_wire_connector(k,true).connect_to(b.get_wire_connector(k,true))))"""))
if __name__ == "__main__": S = hook(); print(clashes(S)); print(S.bill())
