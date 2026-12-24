"""writes p14e.plan: three workshops, each a list of (recipe file, what must be in stock before the next one)"""
def track(name, hand, jobs, first="", last=""):
    o = ["[ # " + name] + ([first] if first else [])
    for f, cond in jobs:
        if f.startswith("!"): o.append("  " + f[1:]); 
        else: o += [f"  decon {hand},{hand}", "  at +1m", f"  paste out/_m_{f}.fkp @0,0 ghosts"]
        if cond: o.append("  when " + cond)
    return "\n".join(o + [last, "]"])
have = lambda i, n: f"have {i} >= {n}"
P = ["# all on the ground first: power that does not run out, a field of accumulators, the goods of the outpost, and the parts of twenty rockets by the silo; the ship is built last,\n# because over Fulgora her guns eat 1,800 magazines an hour (p14d)\nfrom p14c",
 "decon -55,-102,-55,-102                            # the floor shop stops: 570 are enough, and it eats all the steel",
 "paste out/s26_silochest.fkp @0,0 ghosts\n[\n  decon -27,-86,-27,-86\n  at +20s\n  paste out/s27_circuits.fkp @0,0 ghosts\n]\ncarry uranium-fuel-cell 8 in @-31,-115 --name passive-provider-chest",
 track("unit 4", "-23,-108", [("pipe", have("pipe", 60)), ("turret3", have("gun-turret", 25)), ("rchest", have("requester-chest", 25)), ("pchest", have("passive-provider-chest", 33)), ("stchest", have("storage-chest", 4)), ("pipe", have("pipe", 90)),
   ("!when done n_f", ""), ("crobot", have("construction-robot", 32)), ("am2", have("assembling-machine-2", 11))], last='  n_b: warn "turrets, chests, robots are in stock"'),
 track("unit 3", "-23,-113", [("!when have pipe >= 40", ""), ("!paste out/s24_solidfuel.fkp @0,0 ghosts", ""), ("boiler", have("boiler", 5)), ("!when have solid-fuel >= 20", ""),
   *[("!decon " + d, "") for d in ("-30,-110,-28,-108", "-26,-110,-24,-108", "-28,-110,-27,-110", "-29,-112,-29,-111", "-25,-112,-25,-111")], ("!at +20s", ""), ("!paste out/_s22_boilers.fkp @0,0 ghosts", ""),
   ("big", have("big-electric-pole", 8)), ("engine", have("steam-engine", 6)), ("solar3", have("solar-panel", 21)), ("pole2", have("medium-electric-pole", 75))], last='  n_a: warn "the outpost\'s power is in stock"'),
 track("unit 2", "-23,-118", [("schest3", have("steel-chest", 40)), ("accu", have("accumulator", 20)), ("!acc: paste out/s25_accus.fkp @0,0 ghosts", "built acc and have accumulator >= 3"), ("schest3", have("steel-chest", 45)), ("pad", have("cargo-landing-pad", 1)), ("frame", have("flying-robot-frame", 12))],
   last='  n_f: warn "accumulators, pad and frames"'),
 "[ when done n_a and done n_b and done n_f\n  save p14d1\n  at +90m\n  save p14e\n]",
 "on study repeat 5m when alert no-research do game --file lua/auto.lua automation logistic chemical space production utility electromagnetic\nend +2400m"]
open("p14e.plan", "w").write("\n".join(P) + "\n")
