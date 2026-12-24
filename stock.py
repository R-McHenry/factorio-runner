"""`when` words for a day's bill: the paste waits until the network holds it, so nothing old is torn up for a strand that cannot be laid yet."""
from grow import bill_new
FREE = {"passive-provider-chest", "requester-chest", "roboport", "storage-chest", "pipe"}
def held(step, start, share=1.0, skip=()):
    b = bill_new(step, start)
    return " and ".join(f"have {k} >= {max(1, int(v * share))}" for k, v in b.items() if k not in FREE and k not in skip and v > 0)
