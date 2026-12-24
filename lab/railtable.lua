-- Measures rail geometry: from a rail end, every extension the planner offers, its end and its signal spots.
local s=game.surfaces.lab or game.create_surface("lab")
s.generate_with_lab_tiles=true s.request_to_generate_chunks({0,0},3) s.force_generate_chunk_requests()
for _,e in pairs(s.find_entities()) do if e.type~="character" then e.destroy() end end
local out,seen={},{}
local queue={{name="straight-rail",position={x=1,y=1},direction=0}}
local function P(p) return {p.x or p[1],p.y or p[2]} end
local n=0
while #queue>0 and n<200 do
  local q=table.remove(queue,1) n=n+1
  for _,e in pairs(s.find_entities()) do if e.type~="character" then e.destroy() end end
  local r=s.create_entity{name=q.name,position=q.position,direction=q.direction,force="player"}
  if r then for _,side in pairs{defines.rail_direction.front,defines.rail_direction.back} do
    local re=r.get_rail_end(side)
    local loc=re.location
    local key=loc.direction
    if not seen[key] then seen[key]=true
      local row={dir=loc.direction,ext={}}
      local ls=P(loc.position)
      for _,x in pairs(re.get_rail_extensions("rail")) do
        local g=x.goal
        row.ext[#row.ext+1]={name=x.name,dx=x.position.x-ls[1],dy=x.position.y-ls[2],d=x.direction,gx=g.position.x-ls[1],gy=g.position.y-ls[2],gd=g.direction}
        queue[#queue+1]={name=x.name,position={x=1+(x.position.x-ls[1])+0,y=1+(x.position.y-ls[2])},direction=x.direction}
      end
      local function S(l) if l then return {l.position.x-ls[1],l.position.y-ls[2],l.direction} end end
      row.out=S(re.out_signal_location) row.inn=S(re.in_signal_location) row.aout=S(re.alternative_out_signal_location) row.ain=S(re.alternative_in_signal_location)
      out[#out+1]=row
    end
  end end
end
rcon.print(helpers.table_to_json(out))
