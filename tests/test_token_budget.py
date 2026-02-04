from llm_guardrail.budget_spec import BudgetSpec
from llm_guardrail.execution_context import ExecutionContext
from llm_guardrail.decisions import Decision
from llm_guardrail.evaluator import BudgetEvaluator


def test_degrades_when_token_budget_near_limit():
    spec = BudgetSpec(
        max_latency_ms=1000,
        max_tokens=100,
        max_retries=2,
        max_concurrent=5,
    )

    ctx = ExecutionContext(tokens_used=90)
    evaluator = BudgetEvaluator()

    assert evaluator.evaluate(spec, ctx) == Decision.DEGRADE
