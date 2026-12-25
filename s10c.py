"""Stage 10c: from the landing on Fulgora (52.5 h), taken up again at the play tool's own checkpoint after the Swift was lost.
Over Fulgora it fires some 1,300 rounds an hour and makes 475: half an hour of waiting there emptied it. The first try of that died too, with 347 rounds in the hub: the plain hands could not fill the turrets as fast as they fire. With fast hands (bench, one flight): hull unhurt, 106 rounds left.
All goods now go down at once and it leaves in the same minute.
The save s10z is that checkpoint (s10b played to the first drop, 52h19m)."""
import re
t=open("s10b.plan").read(); on="\n".join(l for l in t.split("\n") if l.startswith("on ") and not re.match(r"on (homebots|board|up|down|land) ",l))
sp="\n".join(f"  game --file lua/modules.lua in=assembling-machine-2 item=speed-module n=2 box={x},{y},{x+1},{y+1}" for x,y in ((-8,31),(-12,31),(-4,31),(21,27),(17,25),(37,-14),(31,-12),(7,25),(29,-8),(35,-10)))
c=t[t.index("  c: paste out/fulgora_camp"):]
on=on.replace("when done scrap do","when done scrap do")
A="electric-mining-drill=14 transport-belt=75 fast-inserter=49 medium-electric-pole=28 passive-provider-chest=26 requester-chest=13 construction-robot=20"
B="pipe=200 refined-concrete=200 offshore-pump=1 assembling-machine-2=7 chemical-plant=3 electric-engine-unit=200"
D="  game --file lua/spider.lua drop platform=swift over=fulgora spiders=0"
open("s10c.plan","w").write(f"""# Stage 10c: the landing on Fulgora again, all goods down at once, the ship away at once.
from s10z
{on}
on bots repeat 20m when stands rocket-silo >= 1 do game --file lua/botfeed.lua n=80
[
  game --file lua/fasthands.lua on=swift
{D} x=-34 y=-106 {A}
{D} x=-38 y=-110 {B}
  game --file lua/untrash.lua on=fulgora
  at +25s
  game --file lua/route.lua name=swift nauvis:firearm-magazine>90000 fulgora:time>120
{sp}
  at +40s
  game --file lua/untrash.lua on=fulgora
  game --file spider.lua go -36,-108 unit=scout
  game --file spider.lua empty x=-36 y=-108 radius=14 unit=scout
  at +2m
  game --file spider.lua empty x=-36 y=-108 radius=14 unit=scout
  at +2m
  game --file spider.lua empty x=-36 y=-108 radius=14 unit=scout
{c}""")
