-- BENCH ONLY: Gleba as new
if game.surfaces.gleba then game.delete_surface('gleba') end storage.gw=nil for _,t in pairs{'agriculture','yumako','jellynut','heating-tower','biochamber','bioflux','bioflux-processing','bacteria-cultivation','artificial-soil','agricultural-science-pack'} do game.forces.player.technologies[t].researched=false end rcon.print('gone')
