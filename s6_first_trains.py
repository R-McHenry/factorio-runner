"""Stage 6: two trains on the first line; then it runs by itself."""
from s5_line import *
def put_train(r, nose, n=1):
    """A train drawn on a stopping track: robots bring the cars and the first coal."""
    T = Sheet2(); train(T, nose, fuel_n=30); return r.lay(T, "a train at %s" % (nose,), check=False)
def start_trains(r):
    """Every waiting train goes over to its timetable (the switch in the train's window)."""
    return r.lua("local n=0 for _,t in pairs(game.train_manager.get_trains{}) do if t.manual_mode and #t.carriages==3 then t.manual_mode=false n=n+1 end end rcon.print(n..' trains started')")
def main(r):
    B = benches(r); w = Workshop(r, B, {"iron-gear-wheel": 150, "electronic-circuit": 150, "copper-cable": 100, "inserter": 60, "transport-belt": 100}); Q = Quads(r, QUAD); r.agenda = list(AGENDA2)
    for n in N["depot"]: put_train(r, n)
    w.until(lambda: r.ghosts()["_"] == 0, "two trains", limit=60 * MIN); r.go(30 * SEC); r.say(start_trains(r)); r.save("s6"); return w
if __name__ == "__main__":
    r = Run(); r.load("s5b"); main(r); r.go(15 * MIN)
