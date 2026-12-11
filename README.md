# The missing invoice

**Rubber Duck Practitioner Lab · Codebase Understanding · Season 01**

A support engineer can see invoice INV-104 in the March panel. Finance cannot find it in the March export. They ask whether either team should change the software. You are the incoming maintainer. Prepare an evidence-backed handover another engineer can replay without you.

## How to take this assessment

The assessments are always open, free to enter and self-paced. There is no cap on participants. Choose any one, two or all three tracks on the Rubber Duck program website. You can start with this repository and work on your own schedule. The time estimate is a guide to the work involved. Each submission is assessed against its own edition and starting revision.

1. Choose your track and record the edition. For this Git checkout, run `git rev-parse s01-async-v1` to capture the starting commit.
2. Run the public starter checks, investigate with Rubber Duck and prepare the work listed below. Keep your report, patch and evidence private during the assessment. The starter repository is public.
3. Use the private submission field on the program website to send your artifacts or a reviewer-accessible private link. Identify the track, edition and starting commit. A public pull request on the challenge repository is unnecessary.
4. The reviewer runs independent automated checks and scores the published rubric asynchronously. If anything needs clarification, you can explain it in writing. You can complete the entire assessment without a call or interview.

The **optional $20 UX study** is a separate written activity. Describe what you tried in Rubber Duck, where the UX helped or blocked you, and how you would use it in your work. A documented blocker is valid feedback. Completing this study is independent of taking or passing a challenge.

## Run the ticket

Use Python 3.10+ and the standard library. Run these commands from this repository's root.

**Windows:** If `python3` opens the Microsoft Store or is unavailable, use `py -3` (or `python` if it points to Python 3.10+) in every Python command, including the fixture replay. Run `py -3 --version` or `python --version` to check your version. For example, run `py -3 -m unittest discover -s tests -v`.

```sh
python3 -m unittest discover -s tests -v
python3 -m billing panel 2026-03
python3 -m billing export 2026-03
python3 -m billing export 2026-04
```

All invoices and events in the capture are synthetic. Each command runs locally and prints a JSON list of invoice numbers. The repository includes the replay of delivered events. The live broker and external accounting service are outside the exercise.

## Five clues for the handover

1. **Find the two doors.** Locate each surface's entry point. Follow both paths until they reach the records that drive their results. Cite a file and a symbol for each hop.
2. **Follow one identity.** Map the number support sees to its internal identifier, one relevant delivered event and the code that consumes it. Include the event ID. Show how the consumer becomes connected at runtime.
3. **Find the fork in the explanation.** Identify the conditions that assign a month on each surface. Tie your explanation to the actual values for INV-104 in the capture.
4. **Clear a suspect.** Choose a plausible competing explanation. Use a guard in the source and a control invoice in the capture to show which observations that explanation fits.
5. **Make a prediction.** On a copy of the fixture, move only the relevant accounting event for INV-104 to March 31 at 20:00 UTC. Before replaying, predict March and April membership on both surfaces. Record all four outcomes and the one field you changed. Use `python3 -m billing --fixture path/to/copy.json panel 2026-03` and substitute the other surface/month combinations.

## Submit a one-page handover

Use [HANDOVER.md](HANDOVER.md). Allow **60–90 minutes**. You may attach terminal output in an appendix and use Rubber Duck in your IDE, chat or another available surface. Record one concrete question you asked Rubber Duck, the source evidence it returned and how you checked it yourself. A screenshot is optional. Leave application code untouched. A fixture copy is sufficient for the replay.

### Private submission checklist

- Completed handover with the edition, starting SHA, file/symbol citations and an independently checked Rubber Duck reference.
- Original results; your prediction written down before replay; the one-field fixture edit or a private copy; commands and observed results for both months and surfaces.
- Recommendation naming the business owner who should confirm the reporting contract, one affected caller and one question the local replay cannot settle. Attach terminal output if it helps the next maintainer reproduce your work.

## Scoring

| Criterion | Points |
| --- | ---: |
| Both paths, including the consumer registration and invocation | 25 |
| Identifier, data lineage and conditions for both views | 25 |
| Supported incident explanation and evidence against an alternative | 20 |
| Prediction, single-field change and reproducible before/after checks | 20 |
| Handover legibility, Rubber Duck evidence and scope of conclusion | 10 |

Pass at **80/100**, including a correct consumer handoff and a correct replayed prediction. Credential: **Rubber Duck Certified Codebase Analyst**.

## Credential and optional credits

Passing earns this track’s Rubber Duck credential with the edition and exact score. **With distinction** requires at least 90/100 and every passing criterion. You decide whether to share a verified credential.

The program offers two independent grants of product credits. Sharing an earned credential in a disclosed public LinkedIn post qualifies for credits equal to three monthly allowances. Evidence of an accepted contribution to a third-party open-source repository with at least 1,000 GitHub stars, showing how you used Rubber Duck, qualifies for a second three-allowance grant. Submit that proof privately; an extra social post is optional. Each grant can be redeemed once per person across all tracks, for a combined maximum of six monthly credit allowances. See the program rules on the Rubber Duck website for current credit amounts, validity, qualifying evidence and claim instructions.
