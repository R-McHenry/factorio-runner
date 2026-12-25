"""The run: what a player does at the screen, in order. Everything is laid as ghosts and built by robots from what the base holds.

python run.py FOLDER [MINUTES]    a fresh start, played to MINUTES of game time; writes out/<FOLDER>.jsonl (a row a minute)
"""
import json, os, sys, time
from g import G, HERE, ROOT
from organs import *
import seed, program
from fk.api import read_layout
from fk.game import write as fw

WATCH = ["iron-plate", "copper-plate", "steel-plate", "iron-ore", "coal", "stone", "electronic-circuit", "automation-science-pack", "logistic-science-pack",
         "blueprint-deployer", "electric-mining-drill", "stone-furnace", "medium-electric-pole", "transport-belt"]


class Run:
    def __init__(self, folder, save=None):
        self.g = G(folder, fresh=not save, save=save)
        self.P = seed.parts()
        if program.ON:   # the roots go up without brains: the meristem sends those later
            _, body, _ = program.steps()
            for n in ("coal", "iron", "copper", "copperore", "labs"):
                body[n].shared = set()
                self.P[n] = body[n]
        self.out = os.path.join(HERE, "out", folder + ".jsonl")
        open(self.out, "w").close()
        self.next = self.g.g.tick()
        self.laid = set()
        self.keep = []        # (condition, action) looked at every step
        self.t0 = time.time()
        self.told = self.next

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

    def study(self):
        """what can be begun now on the way to the first goal that is not reached; then LATER; with packs that are made already"""
        lua = """local F=game.forces.player local st=F.get_item_production_statistics('nauvis') local o,seen={},{}
          local function can(t) if t.prototype.research_trigger then return false end for _,p in pairs(t.prerequisites) do if not p.researched then return false end end
            for _,i in pairs(t.research_unit_ingredients) do if st.get_input_count(i.name)==0 or i.name=='chemical-science-pack' and game.tick>60*3600 and st.get_flow_count{name=i.name,category='input',precision_index=defines.flow_precision_index.ten_minutes}==0 and i.amount*t.research_unit_count>30 then return false end end return true end
          local function walk(t) if t.researched or seen[t.name] then return end seen[t.name]=true if can(t) then o[#o+1]=t.name return end for _,p in pairs(t.prerequisites) do walk(p) end end
          for _,n in ipairs{%s} do if F.technologies[n] then walk(F.technologies[n]) end if #o>0 then break end end rcon.print(table.concat(o,' ',1,math.min(#o,3)))"""
        t = self.g.lua(lua % ",".join(f"'{t}'" for t in GOALS + LATER))
        if not t.strip():     # the list is done: the cheapest that red, green and blue packs can still buy
            t = self.g.lua("""local F=game.forces.player local b local k={['automation-science-pack']=1,['logistic-science-pack']=1,['chemical-science-pack']=F.get_item_production_statistics('nauvis').get_flow_count{name='chemical-science-pack',category='input',precision_index=defines.flow_precision_index.ten_minutes}>0 and 1 or nil}
              for n,t in pairs(F.technologies) do if not t.researched and t.enabled and not t.prototype.research_trigger then local ok=true for _,p in pairs(t.prerequisites) do ok=ok and p.researched end
              for _,i in pairs(t.research_unit_ingredients) do ok=ok and k[i.name] end if ok and (not b or t.research_unit_count<b.research_unit_count) then b=t end end end rcon.print(b and b.name or '')""")
        self.research(*t.split())

    def carry(self, x, y, item, n, name=None):
        fw.carry(self.g.g, (x, y), item, n, "in", name=name)

    def recipe(self, i, rec, limit):
        self.g.lay(encode(seed.bench_part(i, rec, limit).page("bench")), 0, 0)
        self.say("bench", i, "makes", rec, "to", limit)

    def decon(self, n):
        self.laid.discard(n)
        c = self.P[n]
        for k, e in c.ents.items():
            if k in c.shared:
                continue
            self.g.lua(f"for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{position={{{e['x']}+.5,{e['y']}+.5}},force='player'}}) do if e.name=='{e['name']}' or e.name=='entity-ghost' then e.order_deconstruction('player') end end rcon.print(1)")
        self.say("order out", n)

    def warm(self):
        return float(self.g.lua("local r=game.surfaces.nauvis.find_entities_filtered{name='nuclear-reactor'}[1] rcon.print(r and r.temperature or 0)")) > 520

    def every(self, minutes, act):
        t = self.g.g.tick() + minutes * 3600
        self.keep.append((lambda: self.g.g.tick() >= t, lambda: (act(), self.every(minutes, act))))

    def stands(self, name, x, y):
        return self.g.lua(f"rcon.print(game.surfaces.nauvis.find_entity('{name}',{{{x}+.5,{y}+.5}}) and 1 or 0)") == "1"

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
        short = {"electric-mining-drill": "drill", "stone-furnace": "furn", "assembling-machine-1": "am", "blueprint-deployer": "depl", "entity-ghost": "ghosts", "iron-plate": "fe", "copper-plate": "cu",
                 "steel-plate": "st", "electronic-circuit": "circ", "medium-electric-pole": "pole", "transport-belt": "belt", "automation-science-pack": "red", "logistic-science-pack": "green"}
        n = " ".join(f"{short.get(k, k)}{v}" for k, v in r["n"].items() if v)
        h = " ".join(f"{short.get(k, k)}{v}" for k, v in r["have"].items())
        self.say(f"know {r['known']} {r['tech']} {r['prog']:.0%} | {n} | {h} | red {r['made']['automation-science-pack']} green {r['made']['logistic-science-pack']} | log {r['deploys']}")


ROOT_OF = {"iron": [(-7, 50), (-8, 68)], "coal": [(40, 48)], "copper": [(-7, 12)], "copperore": [(-40, 29)], "packs": [(36, 37)], "labs": [(1, 34)]}


def opening(folder):
    r = Run(folder)
    g = r.g
    made, have, when = r.made, r.have, r.keep.append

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
    r.every(3, lambda: fuel(min(8, have("coal") // 10)) if "yolk" in r.laid and have("coal") >= 40 else None)
    when((lambda: g.g.tick() > t1 + 3 * 3600, again))
    r.until("furnaces", lambda: made("stone-furnace") >= 26)
    r.decon("bench8"), r.lay("bench0")
    r.until("gears", lambda: made("iron-gear-wheel") >= 25 and made("electronic-circuit") >= 85)
    r.decon("bench1"), r.decon("bench2"), r.lay( "bench9", "bench5", "labs", "labfeed")
    r.until("a lab", lambda: made("lab") >= 1)
    r.step()
    r.research("automation", "electric-mining-drill", "recursive-blueprints", "logistics", "steel-processing", "logistic-science-pack")
    r.until("two labs", lambda: made("lab") >= 2)
    r.decon("bench9"), r.lay("bench3")
    r.until("automation", lambda: r.known("automation"))
    r.decon("hearth")
    r.until("machines", lambda: made("assembling-machine-1") >= 2)
    r.lay("bench2", "bench1")
    r.until("machines", lambda: made("assembling-machine-1") >= 3)
    r.lay("bench4")
    when((lambda: r.known("electric-mining-drill"), lambda: (r.recipe(3, "electric-mining-drill", 4), r.lay("coal", "coaltap"))))
    when((lambda: "coal" in r.laid and r.ghosts("coal") <= 4, lambda: (r.lay("iron"), r.lay("coalnorth"), r.lay("copper"), r.lay("copperore"), r.lay("stone"))))
    when((lambda: r.known("electric-mining-drill"), lambda: r.lay("bench7")))
    r.until("recursion", lambda: r.known("recursive-blueprints"), 14)
    r.glance()
    r.g.g.save("opening")
    r.say("saved: opening")
    return r


def growth(r, minutes):
    """from the save `opening` on: brains into the roots, then the wires decide. What the player still does is said here."""
    g, made, have, known, when = r.g, r.made, r.have, r.known, r.keep.append
    gen = encode(genome())

    def root(n, lay=True):
        """lay a root, and put the genome into its deployer(s) as soon as they stand"""
        if lay:
            r.lay(n)
        for x, y in ROOT_OF[n]:
            when((lambda x=x, y=y: r.stands("blueprint-deployer", x, y), lambda x=x, y=y: r.say("genome into", n, (x, y), g.genome(x, y, gen))))
    r.told = g.g.tick()
    for n in ("coal", "iron", "copper", "copperore", "labs"):
        root(n, False)
    pages = genome()["blueprint_book"]["blueprints"]
    for p, x, y in ((1, -8 - 7, 68), (2, -7 - 7, 50), (3, -40 - 7, 29)):     # the first copy of each iron root by hand: the drills lie there
        r.say("page", p, "by hand at", (x, y), g.lay(encode({"blueprint": pages[p - 1]["blueprint"]}), x, y))
    # first what makes circuits, gears and furnaces by the belt, then the brains: a brain costs twenty circuits
    r.decon("yolk"), r.decon("coaltap")
    r.recipe(3, "inserter", 30)
    r.lay("bench6")
    r.until("bench6", lambda: r.ghosts("bench6") == 0)
    r.recipe(2, "electronic-circuit", 150), r.recipe(4, "transport-belt", 150)
    r.until("arithmetic", lambda: made("arithmetic-combinator") >= 1)
    r.recipe(6, "constant-combinator", 10)
    r.lay("wafer", "makers", "kiln", "cablemaker", "bench9")
    r.until("hands", lambda: made("inserter") >= 34)
    r.recipe(3, "assembling-machine-1", 3)
    when((lambda: made("constant-combinator") >= 11 and sum(r.ghosts(n) for n in ("wafer", "makers", "kiln", "cablemaker")) == 0, lambda: r.lay("auto6")))
    when((lambda: made("constant-combinator") >= 10, lambda: r.lay("stock", "auto3")))
    when((lambda: "makers" in r.laid and r.ghosts("makers") == 0, lambda: r.decon("bench0")))
    when((lambda: "cablemaker" in r.laid and r.ghosts("cablemaker") == 0, lambda: r.decon("bench1")))
    r.research("electric-energy-distribution-1", "research-speed-1", "automation-2")
    r.every(5, lambda: r.research(*[t for t in LATER if not known(t)][:6]) if g.lua("rcon.print(#game.forces.player.research_queue)") == "0" else None)
    when((lambda: known("steel-processing"), lambda: r.lay("steel")))
    when((lambda: known("logistic-science-pack"), lambda: (root("packs"), r.lay("bench10"))))
    when((lambda: known("electric-energy-distribution-1"), lambda: (r.decon("bench5"), r.decon("labfeed"), r.lay("bench11"))))
    while g.g.tick() < minutes * 3600:
        r.step(.5)
        if not r.keep and False:
            g.g.save("steady")
            json.dump(sorted(r.laid), open(os.path.join(g.folder, "laid2.json"), "w"))
            r.say("saved: steady (nothing left for the player)")
        if g.g.tick() >= r.told:
            r.glance()
            r.told += 5 * 3600
    r.say("ghosts", r.short())
    g.g.save("end")


def zygote(r, minutes):
    """from the save `opening` on: the player builds the meristem and puts the genome into it, once. Then the player
    only chooses research."""
    g, made, known, when = r.g, r.made, r.known, r.keep.append
    pages, first = program.program()
    gen = encode(genome(pages))
    r.told = g.g.tick()
    r.decon("yolk"), r.decon("coaltap")
    r.recipe(3, "inserter", 30)
    r.lay("bench6")
    r.until("bench6", lambda: r.ghosts("bench6") == 0)
    r.recipe(2, "electronic-circuit", 150), r.recipe(4, "transport-belt", 150)
    r.until("arithmetic", lambda: made("arithmetic-combinator") >= 1)
    r.recipe(6, "constant-combinator", 6)
    r.until("constants", lambda: made("constant-combinator") >= 5)   # two benches, the meristem, its knife
    r.lay("stock", "auto3", "auto6")
    c = Cell()
    program.benches(c, {}, first)
    s = program.stem(program.FIRST, first)
    r.say("meristem", g.lay(encode(s.page("meristem")), 0, 0), g.lay(encode(c.page("wants")), 0, 0))
    r.until("the meristem", lambda: r.short() == "" or all(r.stands(e["name"], e["x"], e["y"]) for k, e in s.ents.items() if e["name"] in ("blueprint-deployer", "constant-combinator", "area-scanner")), 15)
    r.say("genome into the meristem", g.genome(*program.STEM, gen), len(gen), "characters. From here on the wires decide")
    r.glance()
    g.g.save("zygote")
    r.research("logistics", "steel-processing", "logistic-science-pack")
    tape(r, pages, minutes)


def tape(r, pages, minutes, seen=0, laid=0):
    """the game goes on by itself; here it is only watched, and research chosen"""
    g = r.g
    r.every(1, lambda: r.study() if g.lua("rcon.print(#game.forces.player.research_queue)") == "0" else None)
    # the lap gives the bench of the blue packs away: what needs them then stands still and is dropped
    r.every(10, lambda: g.lua("""local F=game.forces.player local t=F.current_research if t and game.tick>60*3600 then for _,i in pairs(t.research_unit_ingredients) do if i.name=='chemical-science-pack' and F.get_item_production_statistics('nauvis').get_flow_count{name=i.name,category='input',precision_index=defines.flow_precision_index.ten_minutes}==0
      then local l=game.surfaces.nauvis.find_entities_filtered{name='lab'} local w=0 for _,q in pairs(l) do if q.status==defines.entity_status.missing_science_packs then w=w+1 end end if w>#l/2 then while F.current_research do F.cancel_current_research() end end end end end rcon.print(1)"""))
    # a save every game hour, for the lap has none of its own (h1, h2, ...)
    r.every(60, lambda: g.g.save(f"h{int(g.g.tick() // 216000)}"))
    tape = len(program.steps()[2])        # behind it the lap, and the territory's pages
    last, left = g.g.tick(), tape - laid
    while g.g.tick() < minutes * 3600:
        r.step(1)
        for l in g.j(f"remote.call('seed','log',{seen + 1})") or []:
            seen += 1
            if l["k"] == "deploy" and (l["x"], l["y"]) == program.STEM:
                last, left = l["t"], max(0, tape - 1 - (l["p"] - program.FIRST))
                if l["p"] % 2 == 0 and left:
                    g.g.save(f"p{l['p']}")
                r.say("THE MERISTEM LAYS", l["p"], pages[l["p"] - program.FIRST]["blueprint"]["label"], "things", l["n"])
        if g.g.tick() >= r.told:
            r.glance()
            r.told += 5 * 3600
        if left and g.g.tick() - last > 240 * 3600:
            r.say("STUCK: the bill of the next page is not met; missing", stuck(r, pages, left))
            break
    r.say("ghosts", r.short())
    g.g.save("end")


def stuck(r, pages, left):
    """what the waiting page asks for and the stock does not hold"""
    k = len(program.steps()[2]) - left
    bill = program.bills()[k][3]
    return pages[k]["blueprint"]["label"], {n: (r.have(n), v) for n, v in bill.items() if r.have(n) < v}


GOALS = ["electric-energy-distribution-1", "automation-2", "research-speed-1", "chemical-science-pack", "gun-turret", "construction-robotics", "logistic-robotics",
         "physical-projectile-damage-1", "weapon-shooting-speed-1", "worker-robots-speed-1", "worker-robots-storage-1", "worker-robots-speed-2", "mining-productivity-1", "mining-productivity-2"]      # robots carry everything: they come first
LATER = ["electric-energy-distribution-1", "automation-2", "research-speed-1", "engine", "fluid-handling", "oil-gathering", "oil-processing", "plastics", "advanced-circuit",
         "sulfur-processing", "chemical-science-pack", "battery", "advanced-oil-processing", "lubricant", "electric-engine", "robotics", "construction-robotics",
         "fast-inserter", "logistics-2", "advanced-material-processing", "stone-wall", "gun-turret", "military", "research-speed-2", "toolbelt", "solar-energy",
         "physical-projectile-damage-1", "weapon-shooting-speed-1", "military-2", "physical-projectile-damage-2", "weapon-shooting-speed-2", "circuit-network", "railway", "landfill", "concrete"]

if __name__ == "__main__":
    folder, minutes = sys.argv[1], float(sys.argv[2])
    if "resume" in sys.argv:    # a save p<N> taken along the tape: a new genome goes into the meristem, the rest stands
        save = sys.argv[sys.argv.index("resume") + 1]
        r = Run(folder, save=save)
        r.told = r.g.g.tick()
        pages, _ = program.program()
        r.say("genome", r.g.genome(*program.STEM, encode(genome(pages))))
        # cells keep the copy they were born with; in a run from the kit it is this same book
        r.say("copies", r.g.lua(f"local S=game.surfaces.nauvis local s=S.find_entity('blueprint-deployer',{{{program.STEM[0]}.5,{program.STEM[1]}.5}}).get_inventory(1)[1] local n=0 for _,d in pairs(S.find_entities_filtered{{name='blueprint-deployer'}}) do local q=d.get_inventory(1)[1] if q.valid_for_read and q.is_blueprint_book then q.set_stack(s) n=n+1 end end rcon.print(n)"))
        n = r.g.g.lua("rcon.print(remote.call('seed','count'))")
        k = [l["p"] for l in r.g.j("remote.call('seed','log')") if l["k"] == "deploy"]
        k = max(k) + 1 - program.FIRST
        rest = sys.argv[sys.argv.index("resume") + 2:]
        k = int(rest[0]) - program.FIRST if rest else k      # or say which page is next
        # the order that waits is drawn again too
        c = Cell()
        nxt = program.bills()[k]
        r.say("waits for", nxt[0], r.g.lay(encode(program.stem(program.FIRST + k, nxt[3], None).page("stem")), 0, 0))
        tape(r, pages, minutes, int(n), k)
        raise SystemExit
    if "from" in sys.argv:
        r = Run(folder, save=sys.argv[sys.argv.index("from") + 1])
        r.laid = set(json.load(open(os.path.join(r.g.folder, "laid.json"))))
    else:
        r = opening(folder)
        json.dump(sorted(r.laid), open(os.path.join(r.g.folder, "laid.json"), "w"))
        r.keep.clear()
    (zygote if program.ON else growth)(r, minutes)
