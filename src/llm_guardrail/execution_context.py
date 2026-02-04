import time
from pydantic import BaseModel


class ExecutionContext(BaseModel):
    start_time: float = time.time()
    tokens_used: int = 0
    retries_used: int = 0
    concurrent_requests: int = 0
