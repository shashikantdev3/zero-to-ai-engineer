"""Zero to AI Engineer · Python · Part 21 of 25
Slide: Retry budget: may we retry?
Run: python 06_retry_budget_may_we_retry.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (MIN_RETRIES, RATIO, requests, retries, ...),
# so its functions stop with NameError when you call them on their own.
def can_retry() -> bool:
    now = time.monotonic()
    trim(now)
    # small floor for low traffic
    allowance = max(MIN_RETRIES,
                    RATIO * len(requests))
    if len(retries) < allowance:
        retries.append(now)
        return True
    return False
