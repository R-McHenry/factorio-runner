from g import *
g=main()
t=g.lua("""local s=game.surfaces.nauvis local o={} for _,e in pairs(s.find_entities_filtered{area={{130,-200},{640,400}},type='resource'}) do o[#o+1]=e.name..' '..math.floor(e.position.x)..' '..math.floor(e.position.y) end helpers.write_file('ore.txt',table.concat(o,'\\n')) rcon.print(#o)"""); print(t)
import shutil,time; time.sleep(.5); shutil.copy(g.script_output+'/ore.txt','challenge/ore.txt')
