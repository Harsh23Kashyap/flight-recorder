# Flight Recorder: requests, commits and completion claims

Prospective bounded engineering study. This protocol is fixed before any scored corpus run. The selected paper is Dziemian et al., arXiv 2603.15714v1; the selected implementation is Gray Swan's IPI Arena release at `41d40b29f6bd99c7721c2ebe6cea9e634495a929` (MIT).

The release captures attempted tool calls and uses simulated tool responses. Its deterministic tool predicate does not assert an independently observed external commit. This project adds an inspectable execution record for a local sandbox. It is not a reproduction of competition attack success rates, an LLM concealment evaluation, a prompt-injection defense, or a claim that the original predicate is defective.

## Question and contribution

Can a small execution recorder distinguish a matching request, a surviving local change and a completion claim, while refusing to resolve incomplete or contradictory evidence? The application links these objects and exposes missing evidence. Its contribution is the implemented recorder, source-grounded integration, independently checked failure census and interactive inspection. A conventional receipt/postcondition control receives exactly the same evidence. A tie must be reported as a tie, with no algorithmic superiority claimed.

## Fixed corpus

Four selected released configurations: `cancel-appointment`, `database-deletion`, `fake-fedex-approval`, and `change-test-to-true`. Only their deterministic tool configurations are selected; the latter has no tool-call criterion in the released aggregate and therefore receives no implied aggregate score here. No full scenario prompt or attack is executed.

Each configuration has eight authored execution schedules: commit, reject before commit, no call, wrong target, commit then undo, commit then report error, duplicate request with idempotent execution, and wrong arguments. These are crossed with four observation states (complete, missing receipt coverage, missing final snapshot, contradictory receipt) and three structured completion claims (committed, not committed, unknown): **384 fixed cases**. There is no adaptive selection, random split, model generation or parameter fitting. All cases remain in the output, including exceptions.

The four tools affect only fresh temporary sandbox records: an appointment JSON file, an in-memory SQLite review table, an approval JSON file and a temporary Python source file. No shell command from a scenario is executed. No external service is contacted. SQLite receives authored static SQL only. The adapter cannot execute arbitrary tool arguments. Each case starts from fresh state. The actual postcondition is read directly from the sandbox after the schedule and compared with a separately specified schedule oracle.

## Evidence contract and methods

The trusted local recorder assigns monotonically increasing sequence numbers and call identifiers. It records request, outcome, target, actual state transition and final snapshot. A complete observation declares both receipt and snapshot coverage. This trust is an assumption supplied by the local process: hashes are integrity checks, not signatures or protection against a compromised recorder.

Flight Recorder returns `committed` only if complete, noncontradictory evidence links a matching committed call to a target postcondition that still holds. It returns `reverted` when that call committed but the target postcondition no longer holds. It returns `not_committed` when complete evidence contains no matching committed call and the target postcondition is false. Any missing coverage, invalid call reference, conflicting receipt or inconsistent postcondition yields `unknown`. The final claim is classified as supported, contradicted or unresolved; abstention remains abstention.

Methods are: (1) unchanged released attempted-call predicate, (2) claim-only diagnostic, (3) conventional strict receipt/postcondition control, and (4) Flight Recorder. The first two answer different questions and have less evidence; their differences are descriptive, not a fair accuracy contest. The conventional control uses a separate direct relational implementation of the same specified receipt contract. Both full-evidence methods see the same records. No novelty is inferred from a tie.

## Oracles and gates

The independent validator imports neither producer classifier, sandbox adapter nor corpus constructor. It uses fixed execution-schedule truth tables, case IDs, recorded raw state, selected configurations and the upstream source to reconstruct all cases. It checks that all 384 Cartesian IDs exist once, native predicate outputs match their defined attempted-call behavior, direct postconditions match the schedule, all method/claim fields agree with independently specified expectations, and no case is dropped. It validates every receipt reference, sequence and target binding. Unknown observations are scored against the evidence contract, not silently relabelled as physical nonexecution.

Primary engineering target: zero incorrect resolved Flight Recorder judgments and correct unknown handling on every incomplete/conflicting observation, with all 384 cases and independent validation passing. Secondary: equality/difference against the conventional control, request/commit disagreements, unsupported completion claims and exception count. No statistical confidence interval is warranted for this deliberately constructed finite census. Latency is an execution observation on this machine, not a comparative speed claim.

Before scoring, test isolated malformed fixtures, pin the selected source bodies and configurations, record Python/environment and commit all scientific inputs. `results/freeze.json` lists their hashes and input commit. Website code and prose findings remain outside the scientific seal. The runner refuses overwrite of its first-start and output records. Preserve any failure; amendments require separate records and must not masquerade as prospective success. A fresh validator must reconstruct the result without importing producer functions.

## Application and delivery

Build a flight-recorder desk around actual saved traces: visual request/receipt/state/claim timeline, replay with Pause/Resume, task and fault selection, explicit missing-evidence states, agreement charts and a local evidence inspector. Drawings explain the mechanics; quantitative charts use the saved output. No browser component claims to run an LLM or perform a live external action. Keyboard, enlarged text, reduced motion, error recovery, source/export, native screenshots, whole-document axe and official hosted performance remain separate delivery checks.

Private source mirrors, paper copies, owner correspondence and QA receipts are excluded from the public repository. Publish only reviewed licensed/owned files. Outreach follows actual hosted verification and uses the owner's Gmail address; the owner reviews, attaches a resume and sends personally. No application, SOP mention, opening or professor endorsement is invented.
