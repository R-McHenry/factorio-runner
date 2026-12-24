"""The kit's spidertron: ask(items) sets its requests, go(points) walks it, build(points) walks a line of ghosts and stays at each until they stand."""
from bp import *
SP = "local s=S.find_entities_filtered{name='spidertron',force=F}[1] "
def ask(**items):
    items = {k.replace("_", "-"): v for k, v in items.items()}
    t = "{" + ",".join(f"['{k}']={v}" for k, v in items.items()) + "}"
    return lua(SP + f"local p for _,q in pairs(s.get_logistic_point()) do if q.mode==defines.logistic_mode.requester or q.mode==defines.logistic_mode.buffer then p=q end end local c=p.get_section(1) or p.add_section() for i=c.filters_count,1,-1 do c.clear_slot(i) end local i=0 for n,k in pairs({t}) do i=i+1 c.set_slot(i,{{value={{type='item',name=n,quality='normal',comparator='='}},min=k,max=k}}) end P('spider asks',i)")
def trunk(): return jl(SP + "R={} for _,c in pairs(s.get_inventory(defines.inventory.spider_trunk).get_contents()) do R[c.name]=c.count end")
def pos(): return jl(SP + "R={s.position.x,s.position.y,#s.autopilot_destinations}")
def go(*pts, maxmin=4):
    for i, (x, y) in enumerate(pts): lua(SP + (f"s.autopilot_destination={{{x},{y}}}" if i == 0 else f"s.add_autopilot_destination({{{x},{y}}})"))
    t = 0
    while t < maxmin*60:
        run(60); t += 1
        p = pos()
        if p[2] == 0: return p
    print("  spider still walking", p); return p
def near(r=20): return int(lua(SP + f"P(S.count_entities_filtered{{name='entity-ghost',position=s.position,radius={r}}}+S.count_entities_filtered{{to_be_deconstructed=true,position=s.position,radius={r}}})"))
def build(*pts, stay=90, r=19):
    """at each point stays until no ghost is left within r tiles, or `stay` seconds"""
    for pt in pts:
        go(pt); t = 0; last = None
        while t < stay:
            n = near(r)
            if n == 0: break
            run(120); t += 2
        if n: print(f"  spider at {pt}: {n} left near by")
if __name__ == "__main__": print(pos(), trunk())
