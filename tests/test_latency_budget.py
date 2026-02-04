import time
from llm_guardrail.budget_spec import BudgetSpec
from llm_guardrail.execution_context import ExecutionContext
from llm_guardrail.decisions import Decision
from llm_guardrail.evaluator import BudgetEvaluator


def test_blocks_when_latency_exceeded():
    spec = BudgetSpec(
        max_latency_ms=10,
        max_tokens=100,
        max_retries=2,
        max_concurrent=5,
    )

    ctx = ExecutionContext(start_time=time.time() - 1)
    evaluator = BudgetEvaluator()

    assert evaluator.evaluate(spec, ctx) == Decision.BLOCK
