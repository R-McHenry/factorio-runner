"""The game, for scripts: g = G(folder); g.lua(text), g.lay(string, x, y), g.run(minutes)."""
import json, os, shutil, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cells import ROOT
from fk.planner import game as pg
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pack(folder):
    d = os.path.join(folder, "mods")
    os.makedirs(d, exist_ok=True)
    src = os.path.join(HERE, "mod", "recursive-seed")
    with zipfile.ZipFile(os.path.join(d, "recursive-seed_0.1.0.zip"), "w") as z:
        for f in sorted(os.listdir(src)):
            z.write(os.path.join(src, f), "recursive-seed/" + f)
    m = ["base", "elevated-rails", "quality", "recycler", "space-age", "recursive-seed"]
    json.dump({"mods": [{"name": n, "enabled": True} for n in m]}, open(os.path.join(d, "mod-list.json"), "w"))


class G:
    def __init__(self, folder, fresh=False, save=None, kit=None, seed=True):
        self.folder = os.path.join(ROOT, ".game", folder)
        os.makedirs(self.folder, exist_ok=True)
        st = pg.running(self.folder)
        if st and (fresh or save):
            pg.attach(self.folder).stop()
            st = None
        if fresh:
            shutil.rmtree(os.path.join(self.folder, "planner"), ignore_errors=True)
            for f in ("world.json", "record.jsonl"):
                if os.path.exists(os.path.join(self.folder, f)):
                    os.remove(os.path.join(self.folder, f))
        if not st:
            pack(self.folder)
            self.g = pg.start(self.folder, kickoff=seed, kit=kit)
            if save:
                self.g.load(save)
        else:
            self.g = pg.attach(self.folder)

    def lua(self, text):
        return self.g.lua(text).strip()

    def j(self, expr):
        return json.loads(self.lua(f"rcon.print(helpers.table_to_json({expr}))"))

    def run(self, minutes):
        return self.g.run_to(self.g.tick() + int(minutes * 3600), wait_s=3600)

    def text(self, s):
        """a long string into storage-free Lua: pieces kept in a global of the console"""
        self.lua("_G.T = {} rcon.print(1)")
        for i in range(0, len(s), 3000):
            self.lua(f"_G.T[#_G.T+1] = '{s[i:i+3000]}' rcon.print(1)")

    def lay(self, s, x, y, ghosts=True, force="player"):
        """a blueprint string laid by hand: tile x,y is its 0,0"""
        self.text(s)
        return self.lua(f"""local i = game.create_inventory(1) i[1].import_stack(table.concat(_G.T))
          local m = i[1].build_blueprint{{surface = 'nauvis', force = '{force}', position = {{{x}+0.5, {y}+0.5}},
            build_mode = defines.build_mode.forced, raise_built = true}}
          local n = #m
          if {str(not ghosts).lower()} then
            for pass = 1, 3 do for _, q in pairs(m) do if q.valid then q.silent_revive{{raise_revive = true}} end end end
          end i.destroy() rcon.print(n)""")

    def genome(self, x, y, s):
        self.text(s)
        return self.lua(f"rcon.print(tostring(remote.call('seed', 'import', {x}, {y}, table.concat(_G.T))))")
