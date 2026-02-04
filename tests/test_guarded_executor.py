import pytest
from llm_guardrail.guarded_executor import GuardedExecutor
from llm_guardrail.decisions import Decision
from llm_guardrail.errors import BudgetExceededError


class FakeEvaluator:
    def __init__(self, decision):
        self.decision = decision

    def evaluate(self, spec, ctx):
        return self.decision


def test_blocks_execution():
    executor = GuardedExecutor(
        evaluator=FakeEvaluator(Decision.BLOCK),
        spec=None,
    )

    with pytest.raises(BudgetExceededError):
        executor.run(
            ctx=None,
            executor=lambda: "ok",
            fallback=lambda: "fallback",
        )
