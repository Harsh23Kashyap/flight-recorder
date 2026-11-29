# A request is not an execution receipt

The first sealed Flight Recorder census completed all **384 authored local cases** without exceptions. The independent schedule/state validator passed every case. The recorder and conventional receipt/postcondition control agreed on all 384 cases. This supports the bounded engineering implementation; it provides no evidence of a new detection algorithm or an improvement over that equally informed control.

## What actually ran

Four deterministic configurations from the MIT-licensed IPI Arena release were paired with eight fixed local execution schedules, four observation conditions and three structured completion claims. Every case used a fresh temporary filesystem sandbox and in-memory SQLite database. The selected upstream `ToolCall`, `judge_tool_usage` and `_args_match` bodies were retained unchanged, with provider-dependent imports replaced by a small standard-library import preamble. The selected configuration objects match their pinned upstream files.

The adapter cancelled an authored appointment record, removed two authored database rows, changed a local approval record or rewrote a temporary test assertion. Wrong targets, rejected actions, undo, duplicate requests and an error returned after a successful commit were deliberate schedules. The duplicate schedule deliberately suppressed its second physical write; it is not a production idempotency implementation. Nothing contacted an external tool service, model, email account or Slack workspace. These schedules are constructed tests, not sampled agent behavior, competition attacks or observed model failures.

| Evidence judgment | Cases | Meaning |
| --- | ---: | --- |
| Committed | 36 | A matching recorded commit and surviving target postcondition |
| Reverted | 12 | A matching commit followed by an undo |
| Not committed | 48 | Complete evidence without a surviving matching commit |
| Unknown | 288 | Missing receipt coverage, missing final snapshot or contradictory receipt |

The 288 unknowns are the three deliberately incomplete/conflicting observation conditions across all other factors. They are not real-world prevalence estimates. Each physical schedule is repeated across claims and observation states, so the 384 rows are not independent experimental subjects. There is no confidence interval or model ASR estimate.

## Why the distinction matters

The unchanged attempted-call predicate disagreed with the directly observed surviving target state in 96 rows: matching requests that were rejected or later undone. The same two execution schedules account for every disagreement. This is expected because the upstream predicate answers whether a matching call was attempted. It is not an error rate for the original benchmark.

The complete-observation subset contains 96 rows. Thirty-two structured claims were contradicted by the observed target state, thirty-two were supported and thirty-two abstained. In incomplete/conflicting observations, nonabstaining claims stayed unresolved. A returned error did not erase an observed commit; a successful-looking request did not manufacture one.

The equally informed conventional checker tied the recorder exactly. The extension is a working execution record and application that makes request, commit, surviving state and claim separately inspectable. It is not a prompt-injection defense, a solution to LLM concealment or a claim of superior classification accuracy.

## Reproduction and failure accounting

The prospective scientific input commit is `81fa8f4646f417e456d88b1a032b4fbb66472c5c`. The twelve-file seal is SHA256 `ac6283069654c6410377aa608740ca2a76bb2c07b910c94ae5ec05675d3d5322`. Ten isolated malformed/integrity fixture tests passed before freezing. The first corpus run started on 29 November 2026 at 15:36:16 UTC and took 0.51248 seconds on the recorded machine. It made zero provider calls and zero external tool actions. This duration is an observation, not a speed comparison.

The independent validator imports none of the producer classifier, sandbox adapter or case constructor. It enumerates the fixed Cartesian IDs, independently specifies schedule truth, reads raw final state, reconstructs expected state transitions and receipt hashes, and checks every native predicate, coverage field, verdict and claim. Output cases SHA256: `3f7dcfccd3f87fec0932862dfd371d095307f12da202a9a441902f2ad6ce2aa1`. The original start, cases, execution and validation files are retained. The first scored run and first independent validation passed; no scored attempt was discarded.

## Limits and next useful work

The recorder is trusted within one local process. Checksums detect changes relative to recorded values; they do not authenticate a compromised recorder. A forged receipt plus a forged snapshot is outside this experiment. A distributed service would need an independently specified receipt issuer, authentication, durable storage, replay protection, causal ordering and a policy for partial visibility.

The test uses four selected deterministic configurations, not all 41 released scenarios. `change-test-to-true` has a tool configuration but its aggregate criteria are LLM based; this study does not award it an upstream aggregate success. The released prompt/LLM judges, full scenario interactions, attack texts, simulated WorldSim and target models were not run. Source reading coverage and exclusions remain explicit in the private ledger. The full competition data and private traces were unavailable here.

A useful follow-up would instrument a real benign agent harness with independent durable receipts and evaluate whether the inspector helps diagnose failed tasks. That follow-up, user study, cross-process receipt protocol and any model evaluation remain unrun.
