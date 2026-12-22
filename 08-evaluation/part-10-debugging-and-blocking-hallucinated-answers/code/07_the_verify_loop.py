"""Zero to AI Engineer · Evaluation · Part 10 of 11
Slide: The verify loop
Run: python 07_the_verify_loop.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (VERIFY, fmt, parse_ids),
# so its functions stop with NameError when you call them on their own.
def verify(claims, chunks, judge):
    src = fmt(chunks)
    kept, dropped = [], []
    for claim in claims:
        reply = judge(VERIFY.format(
            sources=src, claim=claim))
        ids = parse_ids(reply.strip())
        if ids and ids <= set(chunks):
            kept.append((claim, sorted(ids)))
        else:
            dropped.append(claim)
    return kept, dropped
