"""oil.plan from oil.in: the upgrades' cells filled in."""
import design as D
def up(stage, kind): return "\n".join(f"  upgrade @{e.x + 1},{e.y + 1} {D.AM1} {D.AM2}" for e in D.w.ents if e.stage == stage and e.name == D.AM1 and e.attrs.get("recipe") in kind)
t = open("oil.in").read().replace("{RED2}", up("red", ("automation-science-pack",))).replace("{GREEN2}", up("green", ("logistic-science-pack", "inserter", "electronic-circuit", "iron-gear-wheel")))
t = t.replace("{GUNS}", "\n".join(f"  carry firearm-magazine 10 in @{x},{y}" for x, y in D.GUNS))
open("oil.plan", "w").write("# written by oil.py from oil.in\n" + t)
