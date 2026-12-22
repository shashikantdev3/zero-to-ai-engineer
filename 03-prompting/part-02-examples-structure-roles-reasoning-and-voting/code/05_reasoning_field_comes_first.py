"""Zero to AI Engineer · Prompting · Part 2 of 10
Slide: Reasoning Field Comes First
Run: python 05_reasoning_field_comes_first.py
"""
# Corrected after the video. The part README says what changed and why.
import json, anthropic
client = anthropic.Anthropic()
LABELS = ["access", "hardware", "software",
          "network", "other"]
# evidence first: generated first
schema = {"type": "object",
    "properties": {
        "evidence": {"type": "string"},
        "category": {"type": "string",
                     "enum": LABELS}},
    "required": ["evidence", "category"],
    "additionalProperties": False}
