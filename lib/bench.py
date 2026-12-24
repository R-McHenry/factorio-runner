"""A block on the bench: free entities on a flat surface, its input chests kept full, its output chests emptied, all by
script (nothing of this is in the run). Prints what each item is made at, a minute, and what stands still and why."""
import grid; from grid import *; from cluster import poles
from fk.planner import game as pg
import json
def lab(): return pg.attach('/home/runner/factorio-toolkit/.game/raillab')
def setup():
    grid.X0 = -143; grid.Y0 = -143
    import busblock
def clear(g): g.lua("game.surfaces.flat.request_to_generate_chunks({0,0},8) game.surfaces.flat.force_generate_chunk_requests() for _,e in pairs(game.surfaces.flat.find_entities()) do e.destroy() end")
def bench(g, blocks, minutes=8, pole='medium-electric-pole', warm=4):
    boxes = []
    for b in blocks:
        if b.L.clash: print('CLASH', b.L.clash[:5])
        new = poles(b.L, pole); print(len(new), 'poles, dark', b.L.unpowered[:3], 'parts', b.L.pole_parts)
        # free power
        x, y = b.c(70, 88); b.L.add('electric-energy-interface', x, y, w=0)
        p = min(((e['position']['x'], e['position']['y']) for e in b.L.ents if e['name'] == pole), key=lambda q: abs(q[0]-x)+abs(q[1]-y))
        q = (x, y+2)
        print(b.L.paste(g, 'flat', free=True)); boxes.append((b.ox, b.oy))
        g.lua(f"""local s=game.surfaces.flat local a=s.find_entities_filtered{{name='electric-energy-interface',area={{{{{b.ox},{b.oy}}},{{{b.ox+96},{b.oy+96}}}}}}}[1]
 a.power_production=1e9 a.electric_buffer_size=1e10 a.energy=1e10
 local px,py={p[0]},{p[1]} local n=0 local cx,cy={x},{y}
 local last=s.create_entity{{name='substation',position={{cx,cy-3}},force='player'}} local far=s.find_entities_filtered{{name='{pole}',position={{px,py}}}}[1]
 local w=last.get_wire_connector(defines.wire_connector_id.pole_copper,true) w.connect_to(far.get_wire_connector(defines.wire_connector_id.pole_copper,true),false,defines.wire_origin.script)
 rcon.print('ok')""")
        feed = {}
        for side, ud, items in b.st:
            w, inn = b.cells(side); dx, dy = VEC[inn]
            for k, cs in enumerate(w):
                it = items[k if len(items) > 1 else 0].split('#')[0]
                for cx, cy in cs: X, Y = b.c(cx+dx, cy+dy); feed[f'{X},{Y}'] = [ud, it, X+.5, Y+.5]
        b.feed = list(feed.values())
    allf = [f for b in blocks for f in b.feed]
    fill = f"""local s=game.surfaces.flat for _,f in pairs(helpers.json_to_table('{json.dumps(allf)}')) do local c=s.find_entities_filtered{{position={{f[3],f[4]}},type='container'}}[1]
 if c then if f[1]=='U' then c.insert{{name=f[2],count=2000}} else c.clear_items_inside() end end end
 for _,e in pairs(s.find_entities_filtered{{type='electric-energy-interface'}}) do e.energy=1e10 end"""
    st = "local st=game.forces.player.get_item_production_statistics('flat') local o={} for k,v in pairs(st.input_counts) do o[k]=v end rcon.print(helpers.table_to_json(o))"
    for i in range(warm): g.lua(fill); g.run_to(g.tick()+3600)
    a = json.loads(g.lua(st) or '{}')
    for i in range(minutes): g.lua(fill); g.run_to(g.tick()+3600)
    z = json.loads(g.lua(st))
    print({k: round((v-a.get(k, 0))/minutes) for k, v in z.items() if v != a.get(k, 0)})
    print(g.lua("""local s=game.surfaces.flat local T={} local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
 for _,e in pairs(s.find_entities_filtered{type={'assembling-machine','furnace','chemical-plant','oil-refinery'}}) do local r=e.get_recipe() local k=(r and r.name or e.name)..' '..(N[e.status] or '?') T[k]=(T[k] or 0)+1 end local o={} for k,v in pairs(T) do o[#o+1]=k..'='..v end table.sort(o) rcon.print(table.concat(o,' | '))"""))
