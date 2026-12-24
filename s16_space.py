"""Stage 16: a platform over home that makes space science round its hub, and the pad its packs come down to."""
from s15_silo import *
LEARN16 = ["inserter-capacity-bonus-2", "worker-robots-storage-1", "electric-energy-distribution-2", "braking-force-1", "braking-force-2", "logistic-system", "mining-productivity-2", "inserter-capacity-bonus-3", "research-speed-5", "worker-robots-speed-3", "effect-transmission", "automation-3", "laser-turret", "stronger-explosives-3"]
SILO = (64, -62); PAD = (160, -58)
def begin16(name):
    r, sp, w, g = begin15(name); r.agenda = list(LEARN16); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); return r, sp, w, g
def frames(r):
    """Low density structure from the silo's belt into a chest: collectors, crushers and yellow packs want it."""
    S = Sheet2(); S.tile("fast-inserter", 69, -69, 8, use_filters=True, filters=[{"index": 1, "name": "low-density-structure", "quality": "normal", "comparator": "="}]); S.tile("passive-provider-chest", 69, -70, bar=10); r.lay(S, "a chest for the frames")
def pad(r): S = Sheet2(); S.tile("cargo-landing-pad", *PAD); r.lay(S, "the landing pad")
def first(r, sp, w, g):
    frames(r); w.want = {"space-platform-starter-pack": 1, "cargo-landing-pad": 1}
    w.until(lambda: r.stock("space-platform-starter-pack") and r.stock("cargo-landing-pad"), "starter pack and pad", limit=240 * MIN, hook=g.look); pad(r); r.save("s16a")
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s15c"; r, sp, w, g = begin16(a)
    if a == "s15c": first(r, sp, w, g); a = "s16a"
