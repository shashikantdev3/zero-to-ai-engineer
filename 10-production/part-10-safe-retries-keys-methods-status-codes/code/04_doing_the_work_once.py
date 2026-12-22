"""Zero to AI Engineer · Production and LLMOps · Part 10 of 38
Slide: Doing the work once
Run: python 04_doing_the_work_once.py
"""
# Corrected after the video. The part README says what changed and why.
# Note: this is a fragment from the slide. It uses names set up in the files before it (DONE_TTL, json, redis, tickets),
# so its functions stop with NameError when you call them on their own.
async def run_once(rkey, ph, payload):
    result = await tickets.find(ref=rkey)
    if result is None:
        try:
            result = await tickets.create(
                payload, ref=rkey)
        except tickets.Refused:  # a clear no
            await redis.delete(rkey)
            raise
    done = {"state": "done", "ph": ph,
            "result": result}
    await redis.set(rkey, json.dumps(done),
                    ex=DONE_TTL)
    return result
