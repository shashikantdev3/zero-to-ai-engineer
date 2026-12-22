"""Zero to AI Engineer · Production and LLMOps · Part 10 of 38
Slide: Handling a repeated key
Run: python 03_handling_a_repeated_key.py
"""
# Needs: pip install fastapi
# (checked on 22 December 2026: it runs once the package is installed)
# Note: this is a fragment from the slide. It uses names set up in the files before it (json, redis),
# so its functions stop with NameError when you call them on their own.
from fastapi import HTTPException

async def check_repeat(rkey, ph):
    raw = await redis.get(rkey)
    if raw is None:
        raise HTTPException(409, "Retry")
    stored = json.loads(raw)
    if stored["ph"] != ph:
        raise HTTPException(422, "Key reused")
    if stored["state"] == "pending":
        raise HTTPException(409, "Pending")
    return stored["result"]
