-- the hands that pass packs from the inner labs to the outer ones take the four belt colours only (their own window's filters): without that the pair of hands between
-- two labs swapped purple and yellow for ever, and the outer labs had no red
local s=game.surfaces.nauvis local n=0
for _,b in ipairs{{-136,-7,-110,-5},{-136,5,-110,7}} do for _,e in pairs(s.find_entities_filtered{type='inserter',area={{b[1],b[2]},{b[3],b[4]}}}) do if not e.get_filter(1) then e.use_filters=true for i,k in ipairs{'automation','logistic','chemical','space'} do e.set_filter(i,k..'-science-pack') end e.inserter_filter_mode='whitelist' n=n+1 end end end rcon.print(n..' hands told')
