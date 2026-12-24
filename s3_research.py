"""Stage 3: red and green packs until trains, signals and circuits are known; the stock for the first line grows meanwhile."""
from s2_steel import *
def main(r):
    B = benches(r); Q = Quads(r, QUAD)
    if not r.agenda: r.agenda = list(AGENDA)
    B.set(0, "iron-gear-wheel", 300); B.set(2, "iron-gear-wheel", 300); B.set(1, "electronic-circuit", 200); B.set(3, "copper-cable", 300); B.set(5, "transport-belt", 400); B.set(6, "inserter", 120)
    r.wait(lambda: r.known("gun-turret"), "turrets known", limit=60 * MIN)
    r.wait(lambda: r.known("fast-inserter") and r.known("engine"), "fast hands, engines", limit=90 * MIN, every=MIN)
    r.save("s3a"); r.say({k: v for k, v in r.stock().items() if v > 40})
    r.wait(lambda: r.known("railway"), "railway", limit=150 * MIN, every=MIN); r.save("s3b"); r.say({k: v for k, v in r.stock().items() if v > 40})
if __name__ == "__main__":
    r = Run(); r.load("s2"); main(r)
