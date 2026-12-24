from g import *
def nets(g): return g.lua("""local s=game.surfaces.nauvis local o={} for _,e in pairs(s.find_entities_filtered{name='roboport',force='player'}) do local n=e.logistic_network local k=n and n.network_id or 'none' o[k]=(o[k] or '')..' '..math.floor(e.position.x)..','..math.floor(e.position.y)..':'..math.floor(e.energy/1e6) end for k,v in pairs(o) do rcon.print(k..' ->'..v) end for _,e in pairs(s.find_entities_filtered{ghost_name='roboport'}) do rcon.print('ghost '..e.position.x..','..e.position.y) end""").strip()
if __name__=='__main__': print(nets(main()))
