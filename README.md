# Flight Recorder

A local execution recorder and interactive inspector for requests, commit receipts, surviving state and structured completion claims. It extends four selected deterministic configurations from the released IPI Arena implementation with harmless filesystem and SQLite adapters.

The first prospective 384-case run and independent validation passed. Flight Recorder tied a conventional receipt/postcondition checker on every case; no algorithmic advantage is claimed. All 288 deliberately incomplete or contradictory observations remained unknown. [FINDINGS.md](FINDINGS.md) explains the finite census and its limits; [PROTOCOL.md](PROTOCOL.md) preserves the prospective design.

The website is built from the saved records. Native desktop interactions, responsive reflow, failure recovery, reduced-motion behavior and automated accessibility checks are recorded in QUALITY.md. The [hosted application](https://harsh23kashyap.github.io/flight-recorder/) is published through GitHub Pages. The first official PageSpeed report scored 98 mobile / 100 desktop performance, with 100 accessibility, best practices and SEO on both. Lab scores do not certify full accessibility or real-user performance.

## Reproduce without overwriting the first run

Python 3.11 or later and Node.js are sufficient. The scientific implementation uses only Python's standard library. Run the authored integrity fixtures and source-to-application comparison:


For the commands below, first use the isolated research checkout described in the [reproduction guide](presentation/REPRODUCING.md). This branch also contains maintained website and publishing changes.

```sh
python -m unittest discover -s tests -v
python website/build.py
python website/check_projection.py
node --check website/app.js
node website/check_loader.cjs
```

`python scripts/reproduce.py` copies the sealed scientific inputs into a new temporary directory, reruns all 384 actual local sandbox cases, independently validates them and compares every case byte with the retained first run. Original outputs remain untouched. The first-run scripts intentionally refuse to overwrite their start and result files.

To inspect selected source identities, acquire the pinned release with `python scripts/acquire.py`, then run `python scripts/check_source.py`. Only the `ToolCall` class and two pure deterministic judge bodies are executed; provider clients, scenario commands, the WorldSim runner and attack texts are excluded.

Serve the built application from website/dist using any static server. It loads the retained census, performs no external action and does not invoke a model. A full raw record also includes the sandbox ground truth for validation; evidence judgments use only the observation object.

## Scientific boundaries

The eight execution schedules, four observation states and three structured claims are deliberately constructed. Their frequencies are not deployment estimates. The native attempted-call predicate answers a different question from a commit recorder. Its request/state disagreements are not described as benchmark errors. The conventional control sees the same evidence and ties the recorder.

The trusted recorder runs within one process. Hashes are checksums, not receipt signatures. Cross-process authenticity, real distributed tools, actual LLM concealment, agent attack success rates and a diagnostic user study are unrun follow-ups. The paper and selected source reading coverage are separate from execution coverage.

Authored by Harsh Kashyap. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the MIT source and OFL font notices.
