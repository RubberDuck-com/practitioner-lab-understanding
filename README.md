# The missing invoice

**Rubber Duck Practitioner Lab · Codebase Understanding · Season 01**

A support engineer can see invoice INV-104 in the March panel. Finance cannot find it in the March export. They ask whether either team should change the software. You are the incoming maintainer. Prepare an evidence-backed handover another engineer can replay without you.

## Run the ticket

Use Python 3.10+ and the standard library. Run these commands from this repository's root.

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

Pin the `s01` release commit using `git rev-parse s01`. Submit the report privately to the reviewer; keep the answer key out of the public issue tracker. For your final recommendation identify the business owner who must confirm the reporting contract, one caller affected by changing it, and one question the local replay cannot settle.

## Scoring

| Criterion | Points |
| --- | ---: |
| Both paths, including the consumer registration and invocation | 25 |
| Identifier, data lineage and conditions for both views | 25 |
| Supported incident explanation and evidence against an alternative | 20 |
| Prediction, single-field change and reproducible before/after checks | 20 |
| Handover legibility, Rubber Duck evidence and scope of conclusion | 10 |

Pass at **80/100**, including a correct consumer handoff and a correct replayed prediction. Credential: **Rubber Duck Certified Codebase Analyst**.

The issuer records the edition and exact score. Scores from 90 to 100 receive the designation **with distinction** when all passing criteria are met. Submit the work privately to the designated reviewer.
