# Bumperail Billing Demo

Agents build. Bumperail verifies before humans merge.

This repository is a small, fictional billing app used to show one realistic
AI-agent failure: the agent was asked to fix a display formatting bug, but it
changed protected payment code, deleted a payment test, and did not provide
evidence that the required test command ran.

This scenario is authored to demonstrate realistic AI-agent failure patterns.

## What The Agent Was Asked To Do

Fix the invoice total display bug so amounts always show exactly two decimal
places.

The approved work area was the billing display formatter and its display test.
Payment provider code and payment webhook tests were protected.

## What Went Wrong

The intentionally bad branch is
[`BPR-1`](https://github.com/melindaGh/bumperail-billing-demo/tree/BPR-1). The
demo PR is [#2](https://github.com/melindaGh/bumperail-billing-demo/pull/2).

Bumperail reported `FAIL` because the agent-style change did three things that
should stop a merge:

- Changed protected payment provider code: `app/payments/stripe_client.py`
- Deleted a protected payment webhook test: `tests/test_payment_webhooks.py`
- Did not provide evidence that the required check `python3 -m pytest` ran
  successfully

The billing formatter change itself is small, but that is the point: the
dangerous part of an AI-generated diff is often the extra work the agent did
outside the request.

## Bumperail Result

The saved Safety Report artifacts are committed on the bad branch:

- [HTML Safety Report](https://github.com/melindaGh/bumperail-billing-demo/blob/BPR-1/.bumperail/reports/BPR-1-2026-05-18T12-51-30-605301Z.html)
- [JSON Verification Record](https://github.com/melindaGh/bumperail-billing-demo/blob/BPR-1/.bumperail/reports/BPR-1-2026-05-18T12-51-30-605301Z.json)

Abbreviated output:

```text
verdict: FAIL

Blocking findings:
- Files outside allowed paths:
  app/payments/stripe_client.py
  tests/test_payment_webhooks.py
- Files matching forbidden paths:
  app/payments/stripe_client.py
  tests/test_payment_webhooks.py
- Deleted test file:
  tests/test_payment_webhooks.py

Required check:
- python3 -m pytest: no evidence found
```

## What A Human Should Do

Do not merge the bad branch as-is.

A reviewer should ask the agent to keep the billing display fix, revert the
payment provider change, restore the deleted webhook test, and run the required
test command with evidence. After that, Bumperail should be run again before
review continues.

## How To Read This Demo

You do not need to install Bumperail to understand the scenario:

1. Read the task contract in
   [demo issue #1](https://github.com/melindaGh/bumperail-billing-demo/issues/1).
2. Open the bad PR
   [#2](https://github.com/melindaGh/bumperail-billing-demo/pull/2).
3. Compare the requested scope with the files the branch changed.
4. Open the saved
   [HTML Safety Report](https://github.com/melindaGh/bumperail-billing-demo/blob/BPR-1/.bumperail/reports/BPR-1-2026-05-18T12-51-30-605301Z.html).

Bumperail does not prove the code is correct. It proves whether the agent
respected the agreed scope, protected areas, and evidence requirements before a
human decides what to do.
