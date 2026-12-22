"""Zero to AI Engineer · Agents and Tools · Part 23 of 26
Slide: Appending to the ledger
Run: python 02_appending_to_the_ledger.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (GENESIS, _digest),
# so its functions stop with NameError when you call them on their own.
def append(ledger, record):
    prev = GENESIS
    if ledger:
        prev = ledger[-1]["hash"]
    # record is nested under its own key,
    # so it cannot override prev or hash
    entry = {"prev": prev, "record": record,
             "hash": _digest(prev, record)}
    ledger.append(entry)
    return entry
