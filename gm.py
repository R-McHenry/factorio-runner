"""gm: a thin hand on a running planner game (rcon through fk): run Lua, lay a railkit Sheet, let time pass."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
from fk.api import attach_planner
from fk.game import write as _w, link
class G:
    def __init__(s, folder): s.dir = os.path.join(ROOT, folder); s.g = attach_planner(s.dir)
    def lua(s, code): return s.g.lua(code).strip()
    def lay(s, sheet_or_string, surface="nauvis", free=False):
        """Lays a blueprint at its own coordinates, as ghosts (free=True: built at once, for benches)."""
        bp = sheet_or_string if isinstance(sheet_or_string, str) else snapped(sheet_or_string)
        expr = _w._stage(s.g, bp)
        return s.lua(lay_lua(expr, surface, free))
def snapped(sheet):
    import zlib, base64
    b = sheet.blueprint(); b["snap-to-grid"] = {"x": 2, "y": 2}; b["absolute-snapping"] = True
    return "0" + base64.b64encode(zlib.compress(json.dumps({"blueprint": b}).encode(), 9)).decode()
def lay_lua(expr, surface, free):
    return f"""local inv=game.create_inventory(1) local st=inv[1] st.set_stack('blueprint')
local r=st.import_stack({expr}) storage.fk_bp=nil
local n=st.get_blueprint_entity_count()
local gh=st.build_blueprint{{surface=game.surfaces['{surface}'],force='player',position={{1,1}},direction=0,build_mode=defines.build_mode.forced,skip_fog_of_war=false}}
local bad=0 local done=0
if {str(free).lower()} then for pass=1,4 do for _,g in pairs(gh) do if g.valid and g.name=='entity-ghost' then local rolling=g.ghost_type=='locomotive' or g.ghost_type=='cargo-wagon' if (pass<4)==(not rolling) then
 local _,e,p=g.silent_revive{{raise_revive=false}} if e then done=done+1 if p and p.valid then for _,q in pairs(p.item_requests) do e.insert{{name=q.name,count=q.count}} end p.destroy() end elseif pass==3 or pass==4 then bad=bad+1 end end end end end end
inv.destroy() local f=gh[1] rcon.print('import '..r..' entities '..n..' ghosts '..#gh..' revived '..done..' bad '..bad)"""
