from llm_guardrail.decisions import Decision
from llm_guardrail.errors import BudgetExceededError


class GuardedExecutor:
    def __init__(self, evaluator, spec):
        self.evaluator = evaluator
        self.spec = spec

    def run(self, ctx, executor, fallback):
        decision = self.evaluator.evaluate(self.spec, ctx)

        if decision == Decision.ALLOW:
            return executor()

        if decision == Decision.DEGRADE:
            return fallback()

        raise BudgetExceededError("Execution blocked by budget policy")
