"""The far coal mine: the row at y=-153.5 gives its coal to the trains instead of the steam plant; a new row further south feeds the plant."""
from s40_more_steel import *
def ends():
    """what stands where the row met the plant's belt"""
    return jl("R={} for _,e in pairs(S.find_entities_filtered{type={'transport-belt','splitter','underground-belt'},area={{380,-155},{407,-150}}}) do R[#R+1]={e.name,e.position.x,e.position.y,e.direction} end")
def unhook():
    """robots take the pieces that joined the row to the plant's belt"""
    return lua("local n=0 for _,e in pairs(S.find_entities_filtered{type={'transport-belt','splitter','underground-belt'},area={{398.6,-154},{401.9,-152}}}) do e.order_deconstruction(F) n=n+1 end for _,e in pairs(S.find_entities_filtered{type={'transport-belt','underground-belt'},area={{403.1,-154},{405.9,-152.1}}}) do e.order_deconstruction(F) n=n+1 end P(n)")
def row_west():
    return lua("local n=0 for _,e in pairs(S.find_entities_filtered{type='transport-belt',area={{382,-154},{398.6,-153}}}) do e.direction=defines.direction.west n=n+1 end P(n)")
def south_row():
    p = Plan("south coal row")
    p.belt([(388, -138), (405, -138), (405, -151)])
    for x in (389.5, 392.5, 395.5, 398.5): p.raw("electric-mining-drill", x, -139.5, 8)
    for x in (390.5, 395.5, 401.5): p.raw("electric-mining-drill", x, -135.5, 0)
    return p
def fuel_to_belt():
    """Fe smelter 2: the coal of the first wagon ended in the engines' fuel chest (338.5,75.5); a hand and a short loop bring it onto the coal lane too"""
    lua("for _,e in pairs(S.find_entities_filtered{type='transport-belt',position={336.5,76.5}}) do e.order_deconstruction(F) end for _,e in pairs(S.find_entities_filtered{type='electric-pole',position={337.5,75.5}}) do e.order_deconstruction(F) end P(1)"); run(600)
    p = Plan("fuel chest to belt")
    p.add("fast-transport-belt", 336, 75, N)
    p.add("fast-transport-belt", 336, 74, W); p.add("fast-transport-belt", 335, 74, S); p.add("fast-transport-belt", 335, 75, S); p.add("fast-transport-belt", 335, 76, S); p.add("fast-transport-belt", 335, 77, E)
    p.ins(337, 75, W, "fast-inserter"); p.add("medium-electric-pole", 337, 76)
    return p
