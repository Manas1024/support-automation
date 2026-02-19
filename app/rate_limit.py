import time
from collections import defaultdict, deque
from fastapi import Request, HTTPException

class SimpleRateLimiter:
    def __init__(self, rps: int):
        self.rps = max(1, int(rps))
        self.hits: dict[str, deque[float]] = defaultdict(deque)

    def check(self, request: Request):
        ip = request.client.host if request.client else "unknown"
        now = time.time()
        window = 1.0

        q = self.hits[ip]
        while q and (now - q[0]) > window:
            q.popleft()

        if len(q) >= self.rps:
            raise HTTPException(status_code=429, detail="Too many requests. Please try again.")
        q.append(now)
