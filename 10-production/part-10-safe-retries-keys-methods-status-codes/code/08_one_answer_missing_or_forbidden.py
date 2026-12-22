"""Zero to AI Engineer · Production and LLMOps · Part 10 of 38
Slide: One answer: missing or forbidden
Run: python 08_one_answer_missing_or_forbidden.py
"""
# Needs: pip install fastapi
# (checked on 22 December 2026: it runs once the package is installed)
# Note: this is a fragment from the slide. It uses names set up in the files before it (repo),
# so its functions stop with NameError when you call them on their own.
from fastapi import HTTPException

async def get_ticket_for(user, ticket_id):
    # scoped query: only this tenant's rows
    t = await repo.get(ticket_id,
                       tenant_id=user["tid"])
    if t is None:
        # same answer: missing or not yours
        raise HTTPException(404, "Not found")
    return t
