"""spider: the kit's spidertron as track-layer. It asks the home robots for its load, walks the line and its own robots build."""
from run import *
ST = "local s=game.surfaces.nauvis local v=s.find_entities_filtered{type='spider-vehicle',force='player'}[1] if not v then rcon.print('{}') return end "
class Spider:
    low = 900                                                      # below this health it turns home, whatever it was doing
    def __init__(s, r): s.r = r; s.fled = False
    def hp(s): return float(s.r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] rcon.print(v and v.health or 0)"))
    def foes(s, x, y, rad=52):
        """Spawners and worms round a place, and biters out for blood close to it."""
        return int(s.r.lua(f"local S=game.surfaces.nauvis rcon.print(S.count_entities_filtered{{type={{'unit-spawner','turret'}},force='enemy',position={{{x},{y}}},radius={rad}}}+S.count_entities_filtered{{type='unit',force='enemy',position={{{x},{y}}},radius=30}})"))
    def flee(s):
        s.fled = True; s.r.say("the spider is hurt and goes home", s.hp(), s.at()); s.r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] v.autopilot_destination=nil " + " ".join(f"v.add_autopilot_destination{{{x},{y}}}" for x, y in getattr(s, "back", [])) + " v.add_autopilot_destination{120,24} v.add_autopilot_destination{14,4} rcon.print(1)")
        s.r.wait(lambda: s.r.lua("rcon.print(#game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1].autopilot_destinations)") == "0", "", every=3 * SEC, limit=5 * MIN)
    def at(s): return s.r.js(ST + "return {x=v.position.x,y=v.position.y}" if False else "local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] return {x=v.position.x,y=v.position.y}")
    def trunk(s): return s.r.js("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] local o={_=0} for _,i in pairs(v.get_inventory(defines.inventory.spider_trunk).get_contents()) do o[i.name]=(o[i.name] or 0)+i.count end return o")
    def ask(s, bill):
        """The trunk's own logistic list, as a player sets it in the spider's window."""
        slots = " ".join(f"sec.set_slot({i + 1},{{value={{type='item',name='{k}',quality='normal',comparator='='}},min={int(n)}}})" for i, (k, n) in enumerate(bill.items()))
        return s.r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] local p=v.get_logistic_point(defines.logistic_member_index.spidertron_requester) p.trash_not_requested=false while p.sections_count>0 do p.remove_section(1) end p.enabled=true local sec=p.add_section() " + slots + " rcon.print('asked '..p.sections_count)")
    def unload(s, home=(14, 4), keep=("construction-robot",)):
        """At home the trunk is emptied into the store, but for its crew: what it picked up on the road is wanted by others."""
        s.walk(home); s.r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] local p=v.get_logistic_point(defines.logistic_member_index.spidertron_requester) while p.sections_count>0 do p.remove_section(1) end p.enabled=true local sec=p.add_section() sec.set_slot(1,{value={type='item',name='construction-robot',quality='normal',comparator='='},min=" + ("40" if keep else "0") + "}) p.trash_not_requested=true rcon.print(1)")
        s.r.wait(lambda: all(k in keep or k == "_" for k in s.trunk()), "", every=5 * SEC, limit=2 * MIN)
        s.r.wait(lambda: s.r.lua("rcon.print(game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1].get_inventory(defines.inventory.spider_trash).get_item_count())") == "0", "", every=5 * SEC, limit=8 * MIN) or s.r.say("the trunk's cast-offs still wait")
    def walk(s, *pts, wait=True):
        s.r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] v.autopilot_destination=nil " + " ".join(f"v.add_autopilot_destination{{{x},{y}}}" for x, y in pts) + " rcon.print(1)")
        if wait:
            x, y = pts[-1]
            def there(): return s.r.lua("rcon.print(#game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1].autopilot_destinations)") == "0"
            h0 = s.hp(); safe = max(s.low, 0) if h0 > s.low + 200 else h0 - 400
            s.r.wait(lambda: there() or s.hp() < safe, "", every=3 * SEC, limit=5 * MIN) or s.r.say("spider stands at", s.at(), "wanted", (x, y))
            if s.hp() < safe: s.flee()
    def crew_in(s, limit=45 * SEC):
        """Waits until its robots are back aboard: left behind, they run dry and crawl after it for hours."""
        out = lambda: int(s.r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] local n=v.logistic_cell.logistic_network local k=0 for _,b in pairs(n.construction_robots) do if b.energy>0 and math.abs(b.position.x-v.position.x)+math.abs(b.position.y-v.position.y)<60 then k=k+1 end end rcon.print(k)"))
        t0 = s.r.tick
        while out() and s.r.tick - t0 < limit: s.r.go(3 * SEC)
    def load(s, bill, home=(14, 4), limit=15 * MIN):
        s.walk(home); s.r.say("spider:", s.ask(bill)); 
        def full(): t = s.trunk(); return all(t.get(k, 0) >= n for k, n in bill.items())
        ok = s.r.wait(full, "spider loaded", every=10 * SEC, limit=limit)
        if not ok: t = s.trunk(); s.r.say("spider lacks", {k: n - t.get(k, 0) for k, n in bill.items() if t.get(k, 0) < n})
        s.ask({}); return ok
    def build(s, pts, radius=14, patience=60 * SEC):
        """Walks from point to point and waits at each until nothing it carries for is left to build round it."""
        s.fled = False
        for x, y in pts:
            if s.fled: return False
            n = s.foes(x, y, 44)
            if n > getattr(s, "bold", 0): s.r.say("spider keeps away from", (x, y), n, "foes"); continue
            s.crew_in(); s.walk((x, y)); last, t0 = None, s.r.tick
            while True:
                n = int(s.r.lua(f"local t=game.surfaces.nauvis.find_entities_filtered{{type='spider-vehicle',force='player'}}[1].get_inventory(defines.inventory.spider_trunk) local n=0 for _,g in pairs(game.surfaces.nauvis.find_entities_filtered{{name='entity-ghost',area={{{{{x - radius},{y - radius}}},{{{x + radius},{y + radius}}}}}}}) do if t.get_item_count(g.ghost_prototype.items_to_place_this[1].name)>0 then n=n+1 end end rcon.print(n)"))
                n += orders_at(s.r, x, y, radius)
                if n == 0: break
                if n != last: last, t0 = n, s.r.tick
                elif s.hp() < s.low: s.flee(); return False
                elif s.r.tick - t0 > patience: s.r.say("spider leaves", n, "orders at", (x, y)); break
                s.r.go(5 * SEC)
def bill_of_ghosts(r, x0, y0, x1, y1):
    return {k: v for k, v in r.js(f"local g={{_=0}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{name='entity-ghost',area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do local i=e.ghost_prototype.items_to_place_this[1] g[i.name]=(g[i.name] or 0)+i.count end return g").items() if k != "_"}

def orders_at(r, x, y, rad):
    """Requests for rounds and the like still open round a point."""
    return int(r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{type='item-request-proxy',area={{{{{x - rad},{y - rad}}},{{{x + rad},{y + rad}}}}}}})"))
