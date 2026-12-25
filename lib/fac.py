"""Driver for run 01: talks to an fk planner game, steps its time, pastes blueprints as ghosts.
A Game is one folder under .game/. Time only moves inside run()/until(), so a script replays the same."""
import base64, json, os, re, socket, struct, subprocess, sys, time, zlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class Game:
    def __init__(s, name):
        s.name, s.folder = name, f"{ROOT}/.game/{name}"; s.connect()
    def connect(s):
        ini = json.load(open(f"{s.folder}/planner/state.json")) if os.path.exists(f"{s.folder}/planner/state.json") else {}
        s.pid = ini.get("pid")
        cmd = open(f"/proc/{s.pid}/cmdline").read().split("\0")
        host, port = cmd[cmd.index("--rcon-bind")+1].split(":")
        s.sock = socket.create_connection((host, int(port)), 60); s.sock.settimeout(300)
        s._send(3, cmd[cmd.index("--rcon-password")+1]); s._recv()
        s.studies = s.lua("rcon.print(tostring(F.technologies['circuit-network'].researched))") == "true"
    def _send(s, kind, body):
        b = struct.pack("<ii", 7, kind)+body.encode()+b"\0\0"; s.sock.sendall(struct.pack("<i", len(b))+b)
    def _recv(s):
        def rd(n):
            o = b""
            while len(o) < n:
                c = s.sock.recv(n-len(o))
                if not c: raise EOFError("game closed")
                o += c
            return o
        n = struct.unpack("<i", rd(4))[0]; return rd(n)[8:-2].decode()
    def lua(s, code, js=False):
        wrapped = ("/sc local ok,e=xpcall(function() local S=game.surfaces.nauvis local F=game.forces.player "
                   + code + " end, debug.traceback) if not ok then rcon.print('LUAERR '..e) end")
        s._send(2, wrapped); r = s._recv().strip()
        if r.startswith("LUAERR"): raise RuntimeError(r[:1500]+"\n"+code[:300])
        return json.loads(r) if js else r
    def tick(s): return int(s.lua("rcon.print(game.tick)"))
    def clock(s): t = s.tick()//60; return f"{t//3600}h{t//60%60:02d}m{t%60:02d}"
    WISH = """automation electric-mining-drill logistic-science-pack steel-processing circuit-network automation-2 advanced-material-processing engine fluid-handling oil-gathering research-speed-1 research-speed-2
plastics sulfur-processing advanced-circuit chemical-science-pack modules speed-module advanced-oil-processing lubricant processing-unit productivity-module advanced-material-processing-2 fast-inserter worker-robots-speed-2 effect-transmission research-speed-3
electric-engine battery robotics logistic-robotics railway production-science-pack automation-3 concrete flammables rocket-fuel low-density-structure rocket-silo gun-turret military military-2 weapon-shooting-speed-1 physical-projectile-damage-1 physical-projectile-damage-2 weapon-shooting-speed-2 electric-energy-distribution-1 electric-energy-accumulators landfill utility-science-pack stone-wall military-science-pack research-speed-4 bulk-inserter
space-platform-thruster planet-discovery-vulcanus military-science-pack physical-projectile-damage-3 weapon-shooting-speed-3 logistic-system mining-productivity-1 mining-productivity-2 speed-module-2 inserter-capacity-bonus-1 inserter-capacity-bonus-2 electric-energy-accumulators landfill
planet-discovery-vulcanus planet-discovery-fulgora robotics utility-science-pack planet-discovery-gleba uranium-mining uranium-processing solar-energy laser speed-module-2 productivity-module-2 stack-inserter nuclear-power effectivity-module gate""".split()
    first = []
    def study(s):
        """keep the queue filled, as a player looks after it: the first names whose studies can be paid with packs, what they rest on before them"""
        names = ",".join(f"'{n}'" for n in [*s.first, *s.WISH])
        s.lua("if #F.research_queue<4 then local q={} for _,t in pairs(F.research_queue) do q[t.name]=true end local function add(n) local t=F.technologies[n] if not t or t.researched or q[n] then return true end if t.prototype.research_trigger or not t.enabled then return false end "
              "for p in pairs(t.prerequisites) do if not add(p) then return false end end for _,i in pairs(t.research_unit_ingredients) do if not F.recipes[i.name].enabled then return false end end if #F.research_queue>=7 then return false end if F.add_research(n) then q[n]=true return true end return false end for _,n in pairs{"+names+"} do add(n) end end")
    def run(s, sec):
        if s.studies: s.study()
        s.since = getattr(s, "since", 0)+sec
        if s.since >= 3600:
            s.since = 0; print(s.tell(), flush=True)
            if os.environ.get("KEEP") and not getattr(s, "keeping", False):      # a long wait looks after the mines too: step 40, once an hour
                s.keeping = True
                try:
                    import importlib; k = importlib.import_module("40_drills")
                    if s.lua("rcon.print(S.count_entities_filtered{name='spidertron'})") != "0":      # step 68: it may be on Vulcanus
                        for f in k.FIELDS: k.move(s, f)
                    importlib.import_module("49_chests").chests(s)
                finally: s.keeping = False
        n = int(sec*60); s.lua(f"game.speed=1000 game.tick_paused=true game.ticks_to_run={n}")
        while True:
            left = int(s.lua("rcon.print(game.ticks_to_run)"))
            if left <= 0: return
            time.sleep(min(0.5, max(0.01, left/9000/2)))
    def tell(s):
        """one line: the hour, what lies in stock, the study, what the machines do, and what is wrong with drills, power and fuel"""
        return s.clock()+" "+s.lua("""local n=S.find_logistic_network_by_position({8,8},F) local o='' for _,k in pairs{'iron-ore','copper-ore','coal','stone','iron-plate','copper-plate','steel-plate','stone-brick','electronic-circuit','advanced-circuit','processing-unit','plastic-bar','sulfur','solid-fuel','low-density-structure','rocket-fuel','electric-engine-unit','concrete','automation-science-pack','logistic-science-pack','chemical-science-pack','production-science-pack','space-science-pack'} do local c=n.get_item_count(k) if c~=0 or k:find('plate') then o=o..k:gsub('%-science%-pack','_p'):gsub('electronic%-circuit','ec'):gsub('advanced%-circuit','ac'):gsub('processing%-unit','pu'):gsub('low%-density%-structure','lds')..'='..c..' ' end end
local st={} for k,v in pairs(defines.entity_status) do st[v]=k end local w='' for _,e in pairs(S.find_entities_filtered{force=F,type={'mining-drill','assembling-machine','furnace','lab','reactor','generator','offshore-pump','rocket-silo','beacon'}}) do local k=st[e.status] or '?' local m=e.type=='assembling-machine' or e.type=='furnace' if m or k=='no_minable_resources' or k=='no_power' or k=='low_power' or (k=='no_fuel' and e.type~='reactor') then local r='' if m then local q=e.get_recipe() r=q and ':'..q.name or ':-' end w=w..' ['..e.name:gsub('assembling%-machine','am')..r..' '..(k=='working' and 'ok' or k)..']' end end
local a,c=0,0 for _,x in pairs(S.find_entities_filtered{name='storage-chest'}) do a=a+x.get_inventory(1).count_empty_stacks() end local hit=F.get_entity_build_count_statistics(S).get_output_count('medium-electric-pole')
rcon.print(o..'| '..(F.current_research and F.current_research.name..string.format(' %.2f',F.research_progress) or 'NO RESEARCH')..' |'..w..' | free '..a..' ghosts '..S.count_entities_filtered{name='entity-ghost'}..' cells '..n.get_item_count('uranium-fuel-cell')..' foe '..S.count_entities_filtered{force='enemy'})""")
    def until(s, cond, limit=3600, step=20, what=""):
        """run till the Lua expression `cond` is true; False once `limit` seconds have gone"""
        t = 0
        while True:
            if s.lua(f"rcon.print(tostring(({cond}) and true or false))") == "true": return True
            if t >= limit: print(f"  !! {s.clock()} not reached in {limit}s: {what or cond[:90]}"); return False
            s.run(step); t += step
    def save(s, name):
        s.fk("sim", "save", name)
    def fk(s, *a, quiet=False):
        r = subprocess.run([sys.executable, "-m", "fk", *a, "--folder", s.folder], cwd=ROOT, capture_output=True, text=True, timeout=110)
        if r.returncode and not quiet: print("fk", a, r.stdout[-600:], r.stderr[-600:])
        return r.stdout
    def paste(s, bp, free=False):
        """a blueprint as ghosts (what a player's paste does); free=True revives them: benches only"""
        st = bp.string()
        r = s.lua("local i=game.create_inventory(1) i[1].import_stack([==["+st+"]==]) "
          "local g=i[1].build_blueprint{surface=S,force=F,position={0,0},build_mode=defines.build_mode.forced,skip_fog_of_war=false} "
          "local n=0 " + ("for k=1,4 do for _,e in pairs(g) do if e.valid and e.type=='entity-ghost' then e.silent_revive{raise_revive=true} end end end " if free else "")
          + "rcon.print(#g) i.destroy()")
        if int(r) != len(bp.ents): print(f"  !! paste: {r} of {len(bp.ents)} placed")
        return int(r)

class BP:
    """entities by their centre; wires by (entity, connector). Connectors: 1 red 2 green (combinator in), 3 red 4 green (out), 5 copper"""
    def __init__(s): s.ents, s.wires, s.tiles = [], [], []
    def add(s, name, x, y, d=0, **kw):
        e = dict(entity_number=max([x["entity_number"] for x in s.ents[-3:]] or [0])+1, name=name, position=dict(x=x, y=y), **kw)
        if d: e["direction"] = d
        s.ents.append(e); return e["entity_number"]
    def wire(s, a, ca, b, cb): s.wires.append([a, ca, b, cb])
    def part(s, pred):
        """the entities pred(x, y, name) picks, and the wires between them"""
        o = BP(); o.ents = [e for e in s.ents if pred(e["position"]["x"], e["position"]["y"], e["name"])]; ids = {e["entity_number"] for e in o.ents}
        o.wires = [w for w in s.wires if w[0] in ids and w[2] in ids]; return o
    def check(s):
        """a wire longer than nine tiles is dropped without a word when pasted: say so here"""
        at = {e["entity_number"]: e for e in s.ents}
        for a, _, b, _ in s.wires:
            p, q = at[a]["position"], at[b]["position"]; d = ((p["x"]-q["x"])**2+(p["y"]-q["y"])**2)**.5
            if d > 9.001 and "robo" not in at[a]["name"]: print(f"  !! wire too long {d:.1f}: {at[a]['name']} {p} - {at[b]['name']} {q}")
    def string(s):
        s.check()
        # absolute snapping with an even grid keeps every entity on its written tile
        o = dict(blueprint=dict(item="blueprint", version=562954248388608, icons=[dict(signal=dict(name="pipe"), index=1)],
             entities=s.ents, wires=s.wires, **{"snap-to-grid": dict(x=2, y=2), "absolute-snapping": True}, **(dict(tiles=s.tiles) if s.tiles else {})))
        return "0"+base64.b64encode(zlib.compress(json.dumps(o).encode(), 9)).decode()

def sig(name, type=None, quality=None):
    t = type or ("virtual" if name.startswith("signal-") else "fluid" if name in FLUIDS else "item")
    d = dict(name=name)
    if t != "item": d["type"] = t
    return d
FLUIDS = {"thruster-fuel","thruster-oxidizer","electrolyte","holmium-solution","molten-iron","molten-copper","lava","ammonia","fluorine","lithium-brine","fusion-plasma","water","steam","crude-oil","petroleum-gas","light-oil","heavy-oil","sulfuric-acid","lubricant"}
R, G = dict(red=True, green=False), dict(red=False, green=True)
def cond(a, op, b, first=None, second=None, kind="and"):
    """one decider condition; b a number or a signal; first/second pick the wire colour"""
    c = dict(first_signal=sig(a) if isinstance(a, str) else a, comparator=op, compare_type=kind)
    if isinstance(b, (int, float)): c["constant"] = b
    else: c["second_signal"] = sig(b)
    if first: c["first_signal_networks"] = first
    if second: c["second_signal_networks"] = second
    return c
def out(name, constant=None, nets=None):
    o = dict(signal=sig(name) if isinstance(name, str) else name, copy_count_from_input=constant is None)
    if constant is not None: o["constant"] = constant
    if nets: o["networks"] = nets
    return o
def decider(conds, outs): return dict(decider_conditions=dict(conditions=conds, outputs=outs))
def constant(pairs):
    return dict(sections=dict(sections=[dict(index=1, filters=[dict(index=i+1, name=n, quality="normal", comparator="=", count=c, **({} if sig(n).get("type") is None else dict(type=sig(n)["type"]))) for i, (n, c) in enumerate(pairs)])]))
