"""s26: the chest beside the silo holds the parts of twenty rockets, laid by while nothing flies."""
from lib import *
if __name__ == "__main__":
    L = Lay("s26_silochest"); L.add(REQ, -56, -114, **reqs(processing_unit=400, low_density_structure=1000, rocket_fuel=400)); L.write()
