# The missing invoice

**Rubber Duck Practitioner Lab · Codebase Understanding · Season 01 (edition tag `s01-v2`)**

**You need Rubber Duck to pass this challenge.** Set it up before you start: see [Rubber Duck is required](#rubber-duck-is-required).

A support engineer can see invoice INV-104 in the March panel. Finance cannot find it in the March export. They ask whether either team should change the software. You are the incoming maintainer. Prepare an evidence-backed handover another engineer can replay without you.

### About this edition

The answer is not written down anywhere in this repository. It lives in relationships: which consumer receives which delivered event at runtime, which of several same-named methods actually runs, and which path a timestamp takes before it becomes a month. Names and comments can mislead, and a control invoice can point you the wrong way. Rubber Duck's call graph (including callbacks and dynamic dispatch), data flow and change-impact tools are built for exactly these questions. Use them, and check what they tell you against the code and a replay.

## Rubber Duck is required

You cannot pass this challenge without Rubber Duck. The program website automatically checks that your own Rubber Duck account called Rubber Duck's graph tools on this repository, and that their output shows the relationships the challenge turns on. Text search and reading files are fine for checking your work, but on their own they don't count.

**Set up**

- Connect the Rubber Duck MCP server to your coding agent with [Quickstart with MCP](https://docs.rubberduck.com/getting-started/quickstart) (Claude Code, Cursor, Codex, Antigravity or VS Code).
- Calls made in Rubber Duck Chat don't count toward the evidence yet; use the Rubber Duck MCP in your coding agent.
- Use the same Rubber Duck account you will submit with. Calls made with another account don't count.
- Load this repository at the starting commit, tag `s01-v2` (`79f774dd07aa2167090ae82451147f73aeb9848c`). With the MCP, ask your agent to load it, or call `load_code(repo="RubberDuck-com/practitioner-lab-understanding", commit="79f774dd07aa2167090ae82451147f73aeb9848c")`.

**Which tool for which question**

| Question | Rubber Duck tool |
| --- | --- |
| Who calls this, and what does it call? Includes callbacks, dispatch to subclasses and renamed imports, and the output says whether the list is complete. | `call_chain` (`callers`, `callees` or `both`) |
| What does this name really resolve to, and where is it used? | `lsp_query` with `definition` or `references` |
| Where is something wired up or registered? | `search_code`. Supporting only: it finds text, so confirm what it finds with one of the tools above. |

With the MCP, `call_chain` and `lsp_query` are actions of the `query_action` tool, available once the repository is loaded. You can ask your agent for them by name.

**Evidence**

- Every Rubber Duck call's output ends with a line `Rubber Duck receipt: rdr_...`.
- In your [handover](HANDOVER.md), put the receipt id next to each fact it proves.
- When you submit on the [challenge page](https://rubberduck.com/practitioner-lab/codebase-analysis), the form shows which evidence items your receipts cover. You can submit once the check passes.

**AI agents are welcome**, as long as they call Rubber Duck with your account. An agent that only searches and reads files leaves no receipts, so its work cannot pass the check.

## How to take this assessment

The assessments are always open, free to enter and self-paced. There is no cap on participants. Choose any one, two or all three tracks on the Rubber Duck program website. You can start with this repository and work on your own schedule. The time estimate is a guide to the work involved. Each submission is assessed against its own edition and starting revision.

1. Choose your track and record the edition. For this Git checkout, run `git rev-parse s01-v2` to capture the starting commit.
2. Run the public starter checks, investigate with Rubber Duck and prepare the work listed below. Keep your report, patch and evidence private during the assessment. The starter repository is public.
3. Use the private submission field on the program website to send your artifacts or a reviewer-accessible private link. Identify the track, edition and starting commit. The submission form checks your Rubber Duck receipts before it accepts the submission. A public pull request on the challenge repository is unnecessary.
4. The reviewer runs independent automated checks and scores the published rubric asynchronously. If anything needs clarification, you can explain it in writing. You can complete the entire assessment without a call or interview.

The **optional $20 UX study** is a separate written activity. Describe what you tried in Rubber Duck, where the UX helped or blocked you, and how you would use it in your work. A documented blocker is valid feedback. Completing this study is independent of taking or passing a challenge.

## Run the ticket

Use Python 3.10+ and the standard library. Run these commands from this repository's root.
On Windows, run `py` or `python` wherever this README says `python3`. Typing `python3` there opens the Microsoft Store prompt instead.

```sh
python3 -m unittest discover -s tests -v
python3 -m billing panel 2026-03
python3 -m billing export 2026-03
python3 -m billing export 2026-04
python3 -m billing vat 2026-03
```

All invoices and events in the capture are synthetic. Each command runs locally and prints JSON. The repository includes the replay of delivered events (`fixtures/march.json`). The live broker and external accounting service are outside the exercise.

## Six clues for the handover

1. **Find the two doors.** Locate each surface's entry point. Follow both paths until they reach the records that drive their results. Cite a file and a symbol for each hop.
2. **Follow one identity.** Map the number support sees to its internal key, the reference upstream systems use, every delivered event for INV-104 and, for each event, the code that consumes it. Include the event IDs. Show how each consumer becomes connected at runtime, and which consumer's effect the export finally reads.
3. **Find the fork in the explanation.** Identify every condition that assigns a month on each surface. Tie your explanation to the actual values for INV-104 in the capture, including the ones that are not on the invoice itself.
4. **Clear a suspect.** Choose a plausible competing explanation. Use a guard in the source and a control invoice in the capture to show which observations that explanation fits, and which it does not.
5. **Make two predictions.** On a fresh copy of the fixture for each experiment, change exactly one field: the `effective_at` of the **one delivered event that decides INV-104's export month** (identifying it is part of the task). Experiment A moves it to `2026-03-31T19:30:00Z`; experiment B moves it to `2026-03-31T21:00:00Z`. Before each replay, write down your prediction of INV-104's membership in the March and April panel and the March and April export. Then replay with `python3 -m billing --fixture path/to/copy.json panel 2026-03` and the other surface/month combinations, and record all eight outcomes.
6. **Size a proposed change.** Finance proposes "make the export use plain UTC months, like the panel". Name every other caller whose output that change would move, and what would happen to INV-104 there.

## Submit a one-page handover

Use [HANDOVER.md](HANDOVER.md). Allow **60–90 minutes**. You may attach terminal output in an appendix. Use Rubber Duck through the MCP in your coding agent (see [Rubber Duck is required](#rubber-duck-is-required)). Record one concrete question you asked Rubber Duck, the source evidence it returned with its receipt id, and how you checked it yourself. A screenshot is optional and does not replace a receipt id. Leave application code untouched. Fixture copies are sufficient for the replays.

### Private submission checklist

- Completed handover with the edition, starting SHA, file/symbol citations, Rubber Duck receipt ids next to the facts they prove, and an independently checked Rubber Duck reference.
- Original results; both predictions written down before replay; the one-field fixture edit for each experiment (or private copies); commands and observed results for both months and surfaces.
- Recommendation naming the business owner who should confirm the reporting contract, the callers a proposed change would affect, and one question the local replay cannot settle. Attach terminal output if it helps the next maintainer reproduce your work.
- **Reproducible Rubber Duck evidence (required).** Cover the consumer that decides INV-104's export month (how it is registered and reached) and the callers a proposed change would affect. For each, give the Rubber Duck call (tool and arguments, with the repository loaded at the starting commit), the part of its output you relied on, and its receipt id. The site checks your receipts automatically before you can submit, and the reviewer can re-run any call against the starting commit. Evidence that is missing or does not reproduce fails a required check, whatever the score.

## Scoring

| Criterion | Points |
| --- | ---: |
| Both paths, including the consumer registration and invocation | 25 |
| Identifier, data lineage and conditions for both views | 25 |
| Supported incident explanation and evidence against an alternative | 20 |
| Prediction, single-field change and reproducible before/after checks | 20 |
| Handover legibility, Rubber Duck evidence and scope of conclusion | 10 |

Pass at **80/100**, including a correct consumer handoff, correctly replayed predictions for both experiments, and Rubber Duck evidence that reproduces. A prediction counts only if it was recorded before the replay and the replay confirms it; an experiment that changes a different event or more than one field does not count. Credential: **Rubber Duck Certified Codebase Analyst**.

## Credential and optional credits

Passing earns this track’s Rubber Duck credential with the edition and exact score. **With distinction** requires at least 90/100 and every passing criterion. You decide whether to share a verified credential.

The program offers two independent grants of product credits. Sharing an earned credential in a disclosed public LinkedIn post qualifies for credits equal to three monthly allowances. Evidence of an accepted contribution to a third-party open-source repository with at least 1,000 GitHub stars, showing how you used Rubber Duck, qualifies for a second three-allowance grant. Submit that proof privately; an extra social post is optional. Each grant can be redeemed once per person across all tracks, for a combined maximum of six monthly credit allowances. See the program rules on the Rubber Duck website for current credit amounts, validity, qualifying evidence and claim instructions.
