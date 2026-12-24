"""tail.plan: what is left of oil.plan after its end line, played on in the same game: hands, rounds, silo bench, floor, silo, platform."""
import re, design as D
o = open("oil3.in").read()
g = lambda G, n: "\n".join(f"  carry firearm-magazine {n} in @{x},{y}" for x, y in G)
T = ["warn \"the tail: played on in the same game after oil.plan's end\""]
T.append(f"[ # hands for the last benches\n  recipe @32,-1 {D.AM2} fast-inserter\n" + "  at +20s\n".join("  when have inserter >= 15\n  carry inserter 15 in @32,-1\n" for _ in range(3)) + "]")
T.append("[ # rounds\n" + g(D.GUNS, 10) + "\n  at +20s\n" + g(D.GUNS2, 10) + "\n" + g(D.GUNS3, 10) + "\n]")
a = o.index("[ # the silo's bench"); b = o.index("[ # fast hands: the kit"); s = o[a:b]
s = s.replace("  when research robotics\n", "").replace("  when research rocket-fuel and made iron-chest >= 14\n", "")
T.append(s.strip())
T.append("[ # modules and second-tier assemblers\n" + "\n".join("  game --file up.lua keep=0\n  at +60s" for _ in range(59)) + "\n  game --file up.lua keep=0\n]")
open("tail.plan", "w").write("\n".join(T) + "\nend 3h30m\n")
