-- What a hub or a landing pad asks for, one named list at a time, as its logistics window writes it.
-- ARGS on=PLATFORM-NAME|pad=SURFACE list=N [from=PLANET] ITEM[@QUALITY]=N ...   (a list written again takes the old one's place; no items: emptied)
local kv,F=ARGS.kv,game.forces.player local e
if kv.pad then e=game.surfaces[kv.pad].find_entities_filtered{type="cargo-landing-pad"}[1] else for _,q in pairs(F.platforms) do if q.name==kv.on then e=q.hub end end end
if not e then rcon.print("none stands") return end
local l=e.get_logistic_point(defines.logistic_member_index.logistic_container) if not l then for _,p in pairs(e.get_logistic_point()) do if p.mode==defines.logistic_mode.requester or p.mode==defines.logistic_mode.buffer then l=p end end end
if kv.pad then l.trash_not_requested=true end      -- a platform's rubbish comes down into the pad: robots carry it to store
-- a hub's first list is the game's own (what its ghosts lack): only the manual ones are counted
local k=tonumber(kv.list or 1) local s while true do local c=0 s=nil for i=1,l.sections_count do local q=l.get_section(i) if q.is_manual then c=c+1 if c==k then s=q break end end end if s then break end if not l.add_section() then rcon.print("no section") return end end for i=s.filters_count,1,-1 do s.clear_slot(i) end local i,o=0,{}
for w,n in pairs(kv) do if w~="on" and w~="pad" and w~="list" and w~="from" then i=i+1 local it,q=w:match("([^@]+)@?(.*)") local a,m=n:match("(%d+):?(%d*)")
 local f={value={type="item",name=it,quality=q~="" and q or "normal",comparator="="},min=tonumber(a)} if kv.from then f.import_from=kv.from end if m~="" then f.minimum_delivery_count=tonumber(m) end
 s.set_slot(i,f) o[#o+1]=w.."="..n end end
rcon.print("list "..k..": "..table.concat(o," "))
