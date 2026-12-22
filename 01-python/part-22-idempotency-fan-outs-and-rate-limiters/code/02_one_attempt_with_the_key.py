"""Zero to AI Engineer · Python · Part 22 of 25
Slide: One attempt, with the key
Run: python 02_one_attempt_with_the_key.py
"""
# Needs: pip install httpx
# Note: this is a fragment from the slide. It uses names set up in the files before it (RETRYABLE_STATUS, RetryableError),
# so its functions stop with NameError when you call them on their own.
import httpx
async def attempt(client, payload, key):
    try:
        r = await client.post(
            "/tickets", json=payload,
            headers={"Idempotency-Key": key})
    except httpx.TransportError as e:
        raise RetryableError(repr(e)) from e
    if r.status_code in RETRYABLE_STATUS:
        raise RetryableError(r.status_code)
    r.raise_for_status()
    return r.json()
