"""Survey copy only (TF_FOLDER=.game/survey): generate ground, write it to tf/ground.bin.gz for the make scripts."""
from rc import *
import gzip, pickle
W = (-448, -448, 704, 448)   # x0 y0 x1 y1
if __name__ == "__main__":
    lua("game.tick_paused=true")
    for cy in range(W[1]//32, W[3]//32, 4):
        lua(f"for x={W[0]//32},{W[2]//32-1} do for y={cy},{cy+3} do S.request_to_generate_chunks({{x*32+16,y*32+16}},0) end end S.force_generate_chunk_requests()")
    w, h = W[2]-W[0], W[3]-W[1]
    g = [bytearray(w) for _ in range(h)]     # 0 free 1 water 2 cliff 3 tree 4 rock
    ore = {}                                 # (x,y) -> (letter, amount)
    names = {"iron-ore": "i", "copper-ore": "u", "coal": "c", "stone": "s", "uranium-ore": "n", "crude-oil": "o"}
    for y in range(W[1], W[3], 32):
        t = lua(f"local o={{}} for y={y},{y+31} do local r={{}} for x={W[0]},{W[2]-1} do r[#r+1]=S.get_tile(x,y).collides_with('water_tile') and '1' or '0' end o[#o+1]=table.concat(r) end P(table.concat(o,'\\n'))")
        for j, r in enumerate(t.split("\n")): g[y-W[1]+j] = bytearray(ord(c) - 48 for c in r)
        t = lua(f"local o={{}} for _,e in pairs(S.find_entities_filtered{{area={{{{{W[0]},{y}}},{{{W[2]},{y+32}}}}}, type={{'resource'}}}}) do o[#o+1]=e.name..' '..math.floor(e.position.x)..' '..math.floor(e.position.y)..' '..e.amount end P(table.concat(o,'\\n'))")
        for r in t.split("\n"):
            if r:
                n, x, yy, am = r.split()
                if n in names: ore[int(x), int(yy)] = (names[n], int(am))
        t = lua(f"local o={{}} for _,e in pairs(S.find_entities_filtered{{area={{{{{W[0]},{y}}},{{{W[2]},{y+32}}}}}, type={{'cliff','tree','simple-entity'}}}}) do local b=e.bounding_box local k=e.type=='cliff' and 2 or e.type=='tree' and 3 or 4 o[#o+1]=k..' '..math.floor(b.left_top.x)..' '..math.floor(b.left_top.y)..' '..math.ceil(b.right_bottom.x)..' '..math.ceil(b.right_bottom.y) end P(table.concat(o,'\\n'))")
        for r in t.split("\n"):
            if r:
                k, x0, y0, x1, y1 = map(int, r.split())
                for yy in range(max(y0-W[1], 0), min(y1-W[1], h)):
                    for x in range(max(x0-W[0], 0), min(x1-W[0], w)):
                        c = g[yy][x]
                        if c == 0 or c > k: g[yy][x] = k
    nests = jl("R={} for _,e in pairs(S.find_entities_filtered{force='enemy'}) do if e.type~='unit' then R[#R+1]={e.name,e.position.x,e.position.y} end end")
    pickle.dump(dict(W=W, g=[bytes(r) for r in g], ore=ore, nests=nests), gzip.open(os.path.join(HERE, "ground.bin.gz"), "wb"))
    print(len(ore), len(nests))
