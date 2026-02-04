import time
from llm_guardrail.budget_spec import BudgetSpec
from llm_guardrail.execution_context import ExecutionContext
from llm_guardrail.decisions import Decision


class BudgetEvaluator:
    def evaluate(self, spec: BudgetSpec, ctx: ExecutionContext) -> Decision:
        elapsed_ms = (time.time() - ctx.start_time) * 1000

        if elapsed_ms > spec.max_latency_ms:
            return Decision.BLOCK

        if ctx.retries_used >= spec.max_retries:
            return Decision.BLOCK

        if ctx.concurrent_requests > spec.max_concurrent:
            return Decision.DEGRADE

        if ctx.tokens_used >= spec.max_tokens * 0.9:
            return Decision.DEGRADE

        return Decision.ALLOW
