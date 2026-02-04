from pydantic import BaseModel


class BudgetSpec(BaseModel):
    max_latency_ms: int
    max_tokens: int
    max_retries: int
    max_concurrent: int
