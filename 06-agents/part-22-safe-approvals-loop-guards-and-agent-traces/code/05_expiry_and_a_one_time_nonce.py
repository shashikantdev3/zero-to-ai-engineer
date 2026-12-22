"""Zero to AI Engineer · Agents and Tools · Part 22 of 26
Slide: Expiry and a one-time nonce
Run: python 05_expiry_and_a_one_time_nonce.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (time, verify),
# so its functions stop with NameError when you call them on their own.
USED = set()
def execute_ok(meta, sig, inc, plan, req):
    if not verify(meta, sig, inc, plan, req):
        return False
    if time.time() > meta["exp"]:
        return False
    if meta["nonce"] in USED:
        return False
    # production: atomic insert, durable store
    USED.add(meta["nonce"])
    return True
