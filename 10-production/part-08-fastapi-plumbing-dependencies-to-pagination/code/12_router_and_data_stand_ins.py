"""Zero to AI Engineer · Production and LLMOps · Part 8 of 38
Slide: Router and data stand-ins
Run: python 12_router_and_data_stand_ins.py
"""
# Needs: pip install fastapi
# (checked on 22 December 2026: it runs once the package is installed)
from fastapi import APIRouter, FastAPI

app = FastAPI()
v1 = APIRouter(prefix="/v1")

# stand-ins for your data layer
class FakeDB:
    async def page(self, after, limit):
        return []
db = FakeDB()
encode = str
decode = lambda c: c
