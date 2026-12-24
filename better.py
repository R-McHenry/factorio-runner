"""Machines that stand as something better than the drawing says. The drawing keeps the old name, so that no strand is asked for more and laid anew."""
BETTER = {}
for day, names, to in [
    (6, "gear1 cab1 cab2 ec1 gear2 gi green1 green2 green3 green4 green5 green6 ec2_1 cab3_1 cab3_2 red1 red2 red3 red4 red5", "assembling-machine-2"),
    (11, "rc1 rc2 rc3 rc4 rc5 crc1", "assembling-machine-2"),
    (8, "blue1 blue2 blue3 blue4 blue5 blue6 eng1 eng2 eng3 eng4 eng5", "assembling-machine-2"),
]:
    for n in names.split(): BETTER[n] = (day, to)
