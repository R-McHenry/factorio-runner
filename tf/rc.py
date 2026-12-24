"""Small link to the planner game: lua(), jl() (json answer), run(ticks). Reads port and password from the game folder."""
import json, socket, struct, time, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.environ.get("TF_FOLDER", os.path.join(HERE, "../../.game/main"))

class Rcon:
    def __init__(s):
        r = os.path.join(FOLDER, "planner")
        st = json.load(open(os.path.join(r, "state.json")))
        s.k = socket.create_connection(("127.0.0.1", st["rcon_port"]), 600)
        s.k.settimeout(600)
        s.n = 1
        s._send(3, open(os.path.join(r, "rcon.pw")).read().strip())
        s._recv()
    def _send(s, t, b):
        b = b.encode()
        s.n += 1
        s.k.sendall(struct.pack("<iii", len(b) + 10, s.n, t) + b + b"\0\0")
    def _read(s, n):
        o = b""
        while len(o) < n:
            c = s.k.recv(n - len(o))
            if not c: raise IOError("rcon closed")
            o += c
        return o
    def _recv(s):
        n = struct.unpack("<i", s._read(4))[0]
        d = s._read(n)
        return d[8:-2].decode("utf8", "replace")
    def lua(s, code):
        s._send(2, "/silent-command " + code)
        return s._recv()

_c = None
PRE = "local S=game.surfaces.nauvis local F=game.forces.player local function P(...) local t={} for i=1,select('#',...) do t[i]=tostring((select(i,...))) end rcon.print(table.concat(t,' ')) end "
def lua(code):
    global _c
    if _c is None: _c = Rcon()
    return _c.lua(PRE + code).rstrip("\n")
def jl(code):
    """code ends by setting R; the answer comes back as python data"""
    a = lua("local R " + code + " P(helpers.table_to_json({R}))")
    try: d = json.loads(a)
    except Exception: raise RuntimeError(a[:3000])
    return d[0] if isinstance(d, list) and d else None
def tick(): return int(lua("P(game.tick)"))
def run(ticks):
    """let time move on by ticks, as fast as the machine allows, then stand still"""
    lua(f"game.speed=1000 game.tick_paused=true game.ticks_to_run={int(ticks)}")
    t0 = time.time()
    while int(lua("P(game.ticks_to_run)")) > 0: time.sleep(0.05)
    return time.time() - t0
def mins(m): return run(m * 3600)
def save(name): return lua(f"game.server_save('{name}')")
if __name__ == "__main__":
    a = sys.argv[1]
    print(lua(open(a).read() if os.path.exists(a) else a))
