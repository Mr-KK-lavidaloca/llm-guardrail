# LLM Execution Guardrail & Cost Governor

## One‑line summary

A small, policy‑driven guardrail that decides whether an LLM call should **run, degrade, or fail fast** based on latency, token, retry, and concurrency budgets.

---

## Problem this solves

LLM calls are:

* non‑deterministic in latency
* variable in cost
* prone to retry storms under failure

Most projects focus on *getting output* from an LLM. This project focuses on **preventing silent failures and cost explosions before execution happens**.

---

## What this project does

This module runs **before** an LLM call and evaluates runtime conditions against fixed budgets.

Based on that evaluation, it returns one of three explicit decisions:

* **ALLOW** — execution can proceed
* **DEGRADE** — execution should fall back to a cheaper or cached path
* **BLOCK** — execution must fail fast

The logic is deterministic and side‑effect free.

---

## What this project deliberately does NOT do

* ❌ No UI
* ❌ No prompt engineering
* ❌ No agents or workflows
* ❌ No LLM or API calls
* ❌ No observability or metrics

Those concerns belong to application or execution layers.

---

## Core concepts

### BudgetSpec

Defines **what is allowed**:

* maximum latency
* maximum tokens
* maximum retries
* maximum concurrent executions

### ExecutionContext

Captures **what has already happened** during a request:

* elapsed time
* tokens used
* retries used
* current concurrency

### Decision

An explicit enum:

* `ALLOW`
* `DEGRADE`
* `BLOCK`

This makes behavior auditable and testable.

---

## Architecture (minimal)

```
Request
  ↓
ExecutionContext
  ↓
BudgetEvaluator  →  Decision
  ↓
GuardedExecutor
```

* **BudgetEvaluator** decides
* **GuardedExecutor** enforces

---

## Testing approach

* Test‑driven development (tests written before logic)
* Zero external calls
* No LLM dependencies
* Tests run in < 1 second

Tests assert **policy decisions**, not model output.

---

## Why this is separate from execution logic

Execution systems and policy systems solve different problems:

* execution focuses on *correctness*
* policy focuses on *safety and cost control*

Keeping them separate avoids coupling and allows the guardrail to be reused across projects.

---

## Intended usage

This module is designed to be **called by any project that invokes an LLM**, regardless of framework or architecture.

Integration happens at the application layer, not inside this module.

---

## Why this project exists

The goal was to understand how production systems **decide when not to call an LLM**, not just how to call one.

This project intentionally stays small and focused to keep that signal clear.
