"""Zero to AI Engineer · Python · Part 18 of 25
Slide: Testing the retry path
Run: python 04_testing_the_retry_path.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (RateLimited, asyncio, classify),
# so its functions stop with NameError when you call them on their own.
from unittest.mock import AsyncMock

def test_retries_then_succeeds():
    client = AsyncMock()
    client.complete.side_effect = [
        RateLimited(), " URGENT "]
    result = asyncio.run(
        classify(client, "server down"))
    assert result == "urgent"
    assert client.complete.await_count == 2
