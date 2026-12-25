"""Step 91 (307h): the chemical plant's turns filled. The acid valve stood open for 28 ticks of a turn of 1,800 (two runs of steam, then nothing); gas and light oil were drawn from nearly empty tanks, a trickle. Live change of the standing combinators; 79_oil.py's drawing has the same numbers. 91_turns.py GAME"""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *; V = "game.surfaces.vulcanus"
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False
    print(g.lua(f"""for _,e in pairs({V}.find_entities_filtered{{name='decider-combinator',area={{{{-60,-54}},{{-2,-31}}}}}}) do local cb=e.get_control_behavior() local p=cb.parameters local hit=0 for _,k in pairs(p.conditions) do local n=k.first_signal and k.first_signal.name
if n=='signal-C' and k.constant==28 then k.constant=900 hit=hit+1 end if e.position.y>-36.1 and (n=='petroleum-gas' or n=='light-oil') and k.constant==300 and not k.second_signal then k.constant=1500 hit=hit+1 end end if hit>0 then cb.parameters=p rcon.print(e.position.x..','..e.position.y..' '..hit) end end"""))
