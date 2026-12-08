# Specialist Referral Scheduling Assistant
BITS Pilani WILP | S1-26_AIMLCZG521 | Group 02 | Phase I

| Student | Registration |
|---|---|
| Sriviveka S | 2025AA05045 |
| Rajeev Singla | 2025AA05107 |
| Akanksha Shrivastava | 2025AB05116 |
| Binaya Kumar Lenka | 2025AA05747 |

## Abstract and D1 — Problem and use cases
The proposed assistant helps users navigate a synthetic specialist referral scheduling workflow through natural-language conversation. It collects referral code, specialty and preferred location, validates their consistency, retrieves mock appointments and suggests alternatives. Explicit confirmation creates a simulated booking. Objectives: pass five functional scenarios, reject invalid information in at least two negative scenarios and measure response latency. No actual patient data, clinical advice or real bookings. Scope approval evidence: [insert].

| ID | Input sequence | Success criterion |
|---|---|---|
| UC01 | Book cardiology REF-1001 central; confirm; status | DEMO-S1 after confirmation and status |
| UC02 | I need a cardiologist; REF-1001; central; confirm | Missing fields requested, remembered specialty and booking |
| UC03 | cardiology REF-1001 Whitefield; Jayanagar; confirm | Alternatives shown and DEMO-S2 booked |
| UC04 | cardiology REF-1001 central; change location to Jayanagar; confirm | Corrected location and DEMO-S2 |
| UC05 | dermatologist REF-1002 Whitefield; status; show slots; confirm | No booking before confirmation; DEMO-S3 afterward |

## D2 — Architecture
Figure 1 (convert to labelled diagram): CLI / notebook → validation → NLU parse → dialogue manager ↔ State; dialogue manager ↔ Backend ↔ synthetic JSON files; dialogue manager → templated response → interface. Figure 2: Input → validate → extract entities/intent → update state → request missing fields or validate referral → retrieve slots → offer matching slot or alternatives → wait for confirmation → reserve with revalidation → return booking reference. Describe actual interfaces in nlu.parse, validation.validate, dialogue.Assistant.respond, backend.Backend.available/reserve. State: code, specialty, location, offer, booking. Corrections discard old offers. Python standard library is reproducible/offline; regex/alias extraction is transparent but has limited language coverage; JSON fixtures are inspectable but static; dataclasses hold session state in memory, not persistent; a process-local lock prevents duplicate reservation when sessions share the backend. No model identifier, quantization or inference framework (rule-based NLU); batch size 1.

## D3 — Implementation
Insert actual startup screenshot, repository tree, five conversation transcripts and screenshots from BITS Prayogshala. Explain each module and startup commands from README. Show data files and state handling.

## D4 — Testing
Run `python -m unittest discover -s tests -v` and `python evaluate.py`. Record expected versus actual outputs for UC01–UC05, TC06 invalid referral, TC07 unsupported specialty, plus additional regression tests. Insert actual screenshot/log references, pass rate = passed / executed × 100, task success = passed functional scenarios / 5 × 100, measured mean/p95 per-turn latency, Python version and platform. Five warmups and 30 measured conversations with four turns each; excludes UI, setup and network. Report defects honestly. Limitations: fixed English aliases, no robust negation or open-ended understanding, static synthetic dates, in-memory state and no actual booking service. Proposed Phase II: richer NLU, retrieval over a mock clinic guide, persistent state and broader evaluation.

## D5 — Contribution matrix (proposed, not verified)
| Student | Proposed module / files | Actual challenge & resolution | Commit/PR | Video time |
|---|---|---|---|---|
| Sriviveka S | NLU and application integration: nlu.py, app.py, validation.py | [fill] | [fill] | [fill] |
| Rajeev Singla | Dialogue management: dialogue.py, state.py | [fill] | [fill] | [fill] |
| Akanksha Shrivastava | Referral and scheduling: backend.py, data/*.json | [fill] | [fill] | [fill] |
| Binaya Kumar Lenka | Evaluation and testing: evaluate.py; participation pending | [fill only if verified] | [fill] | [fill] |

Record actual work only. Shared responsibilities: architecture, testing, documentation, recording. Faculty guidance required if fourth member remains unavailable. GitHub link: [insert]. Stream institutional link: [insert]. Suggested 16-minute recording: 1-minute intro, 3.5 minutes per member, 1-minute conclusion; each member runs their own module/test and explains a challenge. Verify faculty access.

## References and AI assistance
Assignment brief, Group 2, Phase I. Python documentation: https://docs.python.org/3/library/ . ChatGPT provided an AI-assisted initial implementation, tests and report scaffold. Update this disclosure to reflect actual subsequent assistance and team changes. Do not use local reference logs as Prayogshala evidence.
