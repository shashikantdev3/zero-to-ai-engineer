"""Zero to AI Engineer · Prompting · Part 9 of 10
Slide: Retry loop, part one: setup
Run: python 03_retry_loop_part_one_setup.py
"""
# Needs: pip install anthropic pydantic
# Note: this is a fragment from the slide. It uses names set up in the files before it (EXTRACT_V2),
# so its functions stop with NameError when you call them on their own.
import anthropic
from pydantic import ValidationError
client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

class NeedsHumanReview(Exception):
    pass
def llm(msgs):
    resp = client.messages.create(
        model=MODEL, max_tokens=300,
        thinking={"type": "disabled"},
        system=EXTRACT_V2, messages=msgs)
    return resp.content[0].text
