from s19_power import *
r=Run(log=False); S=coal_drop(); k=lost(r,S); print(k)
print(r.lua("local s=game.surfaces.nauvis.find_entities_filtered{name='train-stop',position={127,35},radius=.6}[1] local c=s.get_or_create_control_behavior() c.set_trains_limit=true c.trains_limit_signal={type='virtual',name='signal-L'} rcon.print(s.backer_name)"))
r.lay(patch(S,k),"Fuel opens when there is coal")
