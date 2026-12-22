"""Zero to AI Engineer · Agents and Tools · Part 23 of 26
Slide: Verifying the whole chain
Run: python 03_verifying_the_whole_chain.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (GENESIS, _digest),
# so its functions stop with NameError when you call them on their own.
def verify(ledger):
    prev = GENESIS
    for e in ledger:
        if e["prev"] != prev:
            return False
        want = _digest(prev, e["record"])
        if e["hash"] != want:
            return False
        prev = e["hash"]
    return True
