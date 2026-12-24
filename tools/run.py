"""The run: what a player does at the screen, in order. Everything is laid as ghosts and built by robots from what the base holds.

python run.py FOLDER [MINUTES]    a fresh start, played to MINUTES of game time; writes out/<FOLDER>.jsonl (a row a minute)
"""
import json, os, sys, time
from g import G, HERE, ROOT
from organs import *
import seed
from fk.api import read_layout
from fk.game import write as fw

WATCH = ["iron-plate", "copper-plate", "steel-plate", "iron-ore", "coal", "stone", "electronic-circuit", "automation-science-pack", "logistic-science-pack",
         "blueprint-deployer", "electric-mining-drill", "stone-furnace", "medium-electric-pole", "transport-belt"]


class Run:
    def __init__(self, folder, save=None):
        self.g = G(folder, fresh=not save, save=save)
        self.P = seed.parts()
        self.out = os.path.join(HERE, "out", folder + ".jsonl")
        open(self.out, "w").close()
        self.next = self.g.g.tick()
        self.laid = set()
        self.keep = []        # (condition, action) looked at every step
        self.t0 = time.time()

    def say(self, *a):
        print(f"[{self.g.g.tick()/3600:6.1f}m]", *a, flush=True)

    def lay(self, *names):
        for n in names:
            k = self.g.lay(encode(self.P[n].page(n)), 0, 0)
            self.laid.add(n)
            self.say("lay", n, k)

    def fkp(self, f):
        fw.paste(self.g.g, read_layout(os.path.join(HERE, "out", f)), ghosts=True)
        self.say("paste", f)

    def research(self, *t):
        r = fw.research(self.g.g, list(t))
        self.say("research", *t, *[f.msg for f in r.findings])

    def carry(self, x, y, item, n, name=None):
        fw.carry(self.g.g, (x, y), item, n, "in", name=name)

    def recipe(self, i, rec):
        x, y = seed.bench_at(i)
        self.g.lua(f"local S=game.surfaces.nauvis local a=S.find_entity('assembling-machine-1',{{{x}+3.5,{y}+1.5}}) if a then a.set_recipe('{rec}') end "
                   f"local q=S.find_entities_filtered{{ghost_name='assembling-machine-1',position={{{x}+3.5,{y}+1.5}}}}[1] if q then q.set_recipe('{rec}') end rcon.print(1)")
        self.say("bench", i, "makes", rec)

    def decon(self, n):
        c = self.P[n]
        for e in c.ents.values():
            self.g.lua(f"for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{position={{{e['x']}+.5,{e['y']}+.5}},force='player'}}) do if e.name=='{e['name']}' or e.name=='entity-ghost' then e.order_deconstruction('player') end end rcon.print(1)")
        self.say("order out", n)

    def warm(self):
        return float(self.g.lua("local r=game.surfaces.nauvis.find_entities_filtered{name='nuclear-reactor'}[1] rcon.print(r and r.temperature or 0)")) > 520

    def made(self, item):
        return int(self.g.lua(f"rcon.print(math.floor(game.forces.player.get_item_production_statistics('nauvis').get_input_count('{item}')))"))

    def have(self, item):
        return int(self.g.lua(f"local n=0 for _,w in pairs(game.forces.player.logistic_networks.nauvis or {{}}) do n=n+w.get_item_count('{item}') end rcon.print(n)"))

    def known(self, t):
        return self.g.lua(f"rcon.print(tostring(game.forces.player.technologies['{t}'].researched))") == "true"

    def ghosts(self, n):
        """how many of a part's things are not yet built"""
        c = self.P[n]
        pts = ",".join(f"{{'{e['name']}',{e['x']}+{size(e['name'], e['d'])[0]}/2,{e['y']}+{size(e['name'], e['d'])[1]}/2}}" for e in c.ents.values())
        return int(self.g.lua(f"local S,n=game.surfaces.nauvis,0 for _,q in ipairs{{{pts}}} do if not S.find_entity(q[1],{{q[2],q[3]}}) then n=n+1 end end rcon.print(n)"))

    def row(self):
        r = self.g.j("""(function() local S,F=game.surfaces.nauvis,game.forces.player
          local st=F.get_item_production_statistics(S) local o={t=game.tick/3600,made={},n={},have={}}
          for _,i in ipairs{%s} do o.made[i]=st.get_input_count(i) local n=0 for _,w in pairs(F.logistic_networks.nauvis or {}) do n=n+w.get_item_count(i) end o.have[i]=n end
          for _,i in ipairs{'electric-mining-drill','stone-furnace','assembling-machine-1','lab','blueprint-deployer','roboport','entity-ghost','gun-turret','solar-panel'} do o.n[i]=S.count_entities_filtered{name=i} end
          o.tech=F.current_research and F.current_research.name or '-' o.prog=F.research_progress
          local k=0 for _,t in pairs(F.technologies) do if t.researched then k=k+1 end end o.known=k
          o.deploys=remote.call('seed','count') o.poll=S.get_total_pollution() return o end)()""" % ",".join(f"'{w}'" for w in WATCH))
        with open(self.out, "a") as f:
            f.write(json.dumps(r) + "\n")
        self.last = r
        return r

    def step(self, m=.1):
        self.g.run(m)
        for k in list(self.keep):
            if k[0]():
                self.keep.remove(k)
                k[1]()
        while self.g.g.tick() >= self.next:
            self.row()
            self.next += 3600

    def until(self, what, cond, most=7):
        t = self.g.g.tick()
        while not cond():
            self.step()
            if self.g.g.tick() - t > most * 3600:
                self.glance()
                self.say("GAVE UP waiting for", what, self.short())
                raise SystemExit(1)
        self.say("ok:", what)
        return True

    def short(self):
        return self.g.lua("""local n={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost'}) do n[e.ghost_name]=(n[e.ghost_name] or 0)+1 end local o={}
          for k,v in pairs(n) do o[#o+1]=k..' '..v end rcon.print(table.concat(o,', '))""")

    def glance(self):
        r = self.row()
        self.say("know", r["known"], r["tech"], f"{r['prog']:.0%}", r["n"], "have", {k: v for k, v in r["have"].items()}, "deploys", r["deploys"])


ROOT_OF = {"iron": [(-7, 50), (-8, 68)], "coal": [(40, 48)], "copper": [(-7, 12)], "copperore": [(-40, 29)], "packs": [(28, 37)], "labs": [(1, 34)]}


def play(folder, minutes):
    r = Run(folder)
    g = r.g
    gen = encode(genome())
    made, have, when = r.made, r.have, r.keep.append

    def root(n):
        """lay a root, and put the genome into its deployer(s) as soon as they stand"""
        r.lay(n)
        for x, y in ROOT_OF.get(n, ()):
            def there(x=x, y=y):
                return g.lua(f"rcon.print(game.surfaces.nauvis.find_entity('blueprint-deployer',{{{x}.5,{y}.5}}) and 1 or 0)".replace(f"{{{x}.5,{y}.5}}", f"{{{x}+.5,{y}+.5}}")) == "1"
            when((there, lambda x=x, y=y: r.say("genome into", n, (x, y), g.genome(x, y, gen))))

    r.fkp("plant.fkp")
    # the spider's own ten robots would carry what is taken down into its trunk: it walks clear
    g.lua("game.surfaces.nauvis.find_entities_filtered{name='spidertron'}[1].autopilot_destination={50,-35} rcon.print(1)")
    r.lay("grid", "hearth", "bench8", "bench1", "bench2")
    when((r.warm, lambda: r.say("the reactor is warm")))
    r.until("hearth", lambda: r.ghosts("hearth") == 0)
    for x, y in ((22, 22), (30, 22), (22, 19), (30, 19)):
        for f, o in ((x, "iron-ore"), (x + 5, "copper-ore")):
            r.carry(f, y, "coal", 5), r.carry(f, y, o, 50)
    def fuel(n=8):
        for x in (-17, -14, -11, -8, -5):
            r.carry(x, 78, "coal", n - 2), r.carry(x, 80, "coal", n)
    def again():
        for x in (22, 30):
            for y in (19, 22):
                r.carry(x, y, "iron-ore", 50)
        for x, y in ((27, 19), (35, 19)):
            r.carry(x, y, "coal", 3)
    t1 = g.g.tick()
    r.lay("trunk", "west", "yolk")
    when((lambda: r.ghosts("yolk") == 0, fuel))
    when((lambda: g.g.tick() > t1 + 6 * 3600, lambda: fuel(5)))
    when((lambda: g.g.tick() > t1 + 3 * 3600, again))
    r.until("furnaces", lambda: made("stone-furnace") >= 26)
    r.decon("bench8"), r.lay("bench0")
    r.until("gears", lambda: made("iron-gear-wheel") >= 25 and made("electronic-circuit") >= 85)
    r.decon("bench1"), r.decon("bench2"), r.lay( "bench9", "bench5", "labs")
    r.until("a lab", lambda: made("lab") >= 1)
    r.step()
    r.research("automation", "electric-mining-drill", "recursive-blueprints", "logistics", "steel-processing", "logistic-science-pack")
    r.until("two labs", lambda: made("lab") >= 2)
    r.decon("bench9"), r.lay("bench3")
    r.until("automation", lambda: r.known("automation"))
    r.until("machines", lambda: made("assembling-machine-1") >= 2)
    r.lay("bench2", "bench1")
    r.until("machines", lambda: made("assembling-machine-1") >= 3)
    r.lay("bench4")
    when((lambda: r.known("electric-mining-drill"), lambda: (r.recipe(3, "electric-mining-drill"), root("iron"), root("coal"), r.lay("stone", "coalnorth"), root("copper"), root("copperore"))))
    when((lambda: r.known("electric-mining-drill"), lambda: r.lay("bench7")))
    when((lambda: r.known("recursive-blueprints"), lambda: (r.lay("bench6"),)))
    def show(until):
        while g.g.tick() < until * 3600:
            r.step(1)
            if int(g.g.tick() / 3600) % 3 == 0:
                r.glance()
    show(minutes)
    r.say("ghosts", r.short())
    return r


if __name__ == "__main__":
    play(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 30)
