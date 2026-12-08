# Specialist Referral Scheduling Assistant — Group 2
BITS Pilani WILP | S1-26_AIMLCZG521 | Phase I

AI-assisted reference implementation. All referral codes, dates and appointments are synthetic. No real patient data, healthcare advice or bookings. The team must review, extend, test and explain its actual work.

## Setup
Python 3.10 or later. No additional packages or credentials required. Upload the ZIP to the BITS Prayogshala Python/Jupyter workspace, extract it, and open `Group2_Demo.ipynb` inside the `group2_referral` directory. Run cells sequentially. Alternatively, from a terminal in that directory:

```sh
python app.py
python -m unittest discover -s tests -v
python evaluate.py
```

Type `quit` to leave the CLI. Demo: `I need a cardiologist` → `REF-1001` → `Whitefield` → `Jayanagar` → `confirm` → `status`. Use only synthetic values. `reset` clears conversation state but not bookings. A new Assistant with its own Backend resets the mock inventory; use a fresh instance for independent scenarios. A shared Backend supports conflict checking within one process.

## Modules and proposed responsibilities (not completed contributions)
| Member | Registration | Module | Files |
|---|---|---|---|
| Sriviveka S | 2025AA05045 | NLU and application integration | nlu.py, app.py, validation.py |
| Rajeev Singla | 2025AA05107 | Dialogue management | dialogue.py, state.py |
| Akanksha Shrivastava | 2025AB05116 | Referral and appointment scheduling | backend.py, data/referrals.json, data/appointments.json |
| Binaya Kumar Lenka | 2025AA05747 | Evaluation and testing (participation pending) | evaluate.py |

Architecture, testing, report and recording are shared responsibilities. Each member must make a substantive actual implementation contribution, commit it, and demonstrate their own work. If a member remains unavailable, contact faculty rather than fabricating contributions.

## Evaluation and limitations
`evaluate.py` runs 5 functional and 2 negative scenarios with expected/actual comparisons and reports task success, Python/platform and per-turn mean/p95 latency (5 warmups, 30 measured four-turn conversations, batch size 1). `tests/test_system.py` adds regression tests. Model ID, quantization and inference framework: not applicable to rule-based NLU. Fixed English aliases, limited negation and language coverage, fixed mock slots, process-local state and no real authentication or hospital integration. Dates are illustrative, not live. No production readiness claimed.

## Submission
Use the report scaffold and your own Prayogshala screenshots, not the local reference logs as personal evidence. Create a GitHub repo, grant faculty access, use genuine individual commits and preserve the same repository for Phase II. After verification: `git tag -a assignment-1 -m "Phase I submission"` then `git push origin assignment-1`. Record a 12–20 minute Microsoft Stream demo with meaningful equal presentation time, actual file/function evidence, challenges and tests. Verify faculty playback and repo permissions. Acknowledge AI assistance.
