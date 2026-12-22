"""Zero to AI Engineer · Production and LLMOps · Part 9 of 38
Slide: A stand-in model stream
Run: python 04_a_stand_in_model_stream.py
"""
# Needs: pip install fastapi
# (checked on 22 December 2026: it runs once the package is installed)
from fastapi import FastAPI, WebSocket
from fastapi import WebSocketDisconnect
app = FastAPI()

async def llm_stream(text):
    for word in text.split():
        yield word + " "
