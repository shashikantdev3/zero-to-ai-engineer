"""Zero to AI Engineer · Python · Part 21 of 25
Slide: The final decision
Run: python 03_the_final_decision.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (NOT_PROCESSED, UNKNOWN, exc_retryable),
# so its functions stop with NameError when you call them on their own.
def is_retryable(status, exc, *,
                 idempotent, has_key=False):
    safe = idempotent or has_key
    if exc is not None:
        return exc_retryable(exc, safe)
    if status in NOT_PROCESSED:
        return True
    if status in UNKNOWN:
        # a retried 502 refund may double
        return safe
    return False
