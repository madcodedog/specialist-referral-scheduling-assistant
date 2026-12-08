# Specialist Referral Scheduling Assistant — Group 02

**BITS Pilani WILP | Conversational AI (S1-26_AIMLCZG521) | Assignment 1 — Phase I**

## Overview

The Specialist Referral Scheduling Assistant is a Python-based task-oriented conversational application that simplifies specialist appointment scheduling. It collects a synthetic referral code, specialty and preferred location through natural-language interaction, validates the referral, retrieves available appointments and recommends alternatives when the preferred location has no slots. A booking is simulated only after explicit confirmation.

The application uses synthetic data exclusively and does not connect to a hospital or provide clinical advice.

## Features

- Rule-based intent recognition and entity extraction with specialty aliases.
- Multi-turn slot filling and independent conversation state.
- Referral and specialty consistency checks.
- Appointment availability and alternative location recommendations.
- Location corrections, offer review, confirmation and booking status.
- Graceful handling of invalid inputs, declined offers and booking conflicts.
- Automated functional and regression tests with reproducible latency measurement.

## Architecture

```mermaid
flowchart TD
    U[User] --> I[CLI or Jupyter Notebook]
    I --> D[Dialogue manager: Assistant.respond]
    D --> V[Input validation]
    D --> N[Rule-based NLU]
    D <--> S[Session state]
    D <--> B[Scheduling backend]
    B <--> J[(Synthetic JSON data)]
    D --> R[Templated response]
    R --> I
```

The dialogue manager orchestrates validation, language interpretation, state updates and backend calls. No external model or API is needed. The backend manages simulated reservations using process-local sets and a lock to prevent conflicting reservations within a shared backend instance.

## Repository structure

```text
.
├── app.py                   # Interactive terminal interface
├── nlu.py                   # Intent and entity recognition
├── validation.py            # Input validation
├── dialogue.py              # Conversation orchestration
├── state.py                 # Session state
├── backend.py               # Referral lookup and slot reservation
├── evaluate.py              # Scenario and performance evaluation
├── Group2_Demo.ipynb        # Jupyter demonstration
├── data/
│   ├── referrals.json
│   └── appointments.json
├── tests/
│   └── test_system.py       # 15 automated tests
├── requirements.txt
├── test_results.txt
├── evaluation_results.txt
├── REPORT_OUTLINE.md        # Technical project documentation
├── README.md
└── .gitignore
```

## Setup and execution

Python 3.10 or later is recommended. The application uses the Python standard library and does not require API keys, a GPU or additional runtime packages.

```bash
git clone https://github.com/madcodedog/specialist-referral-scheduling-assistant.git
cd specialist-referral-scheduling-assistant
python app.py
```

Repository access is required for cloning. For JupyterLab, open `Group2_Demo.ipynb` in the repository directory and run the cells sequentially. The project was executed in BITS Prayogshala using Python 3.12.3.

### Example interaction

```text
You: I need a cardiologist
Bot: Please enter your synthetic referral code (format REF-1001).
You: REF-1001
Bot: Referral matches specialty. Which location? Bengaluru Central, Whitefield, Jayanagar.
You: Whitefield
Bot: No slots at Whitefield. Alternatives: Bengaluru Central on 18 Dec 2026, 10:00 AM; Jayanagar on 19 Dec 2026, 11:00 AM. Enter an alternative location.
You: Jayanagar
Bot: Available: Jayanagar on 19 Dec 2026, 11:00 AM. Type confirm to simulate booking.
You: confirm
Bot: Simulated appointment confirmed. Booking reference: DEMO-S2.
You: status
Bot: Simulated booking: DEMO-S2
```

Supported commands include `help`, `show slots`, `confirm`, `status`, `no`, `reset` and `quit` (CLI only). Reset clears the conversation state but does not cancel reservations. A fresh independent assistant instance loads a fresh mock inventory; instances sharing a backend share booking availability.

## Testing and evaluation

```bash
python -m unittest discover -s tests -v
python evaluate.py
```

### BITS Prayogshala results — 8 December 2026

| Metric | Result |
|---|---:|
| Functional scenarios passed | 5/5 |
| Negative scenarios passed | 2/2 |
| Scenario turns passed | 24/24 |
| Automated tests passed | 15/15 |
| Functional task success | 100% |
| Automated test runtime | 0.032 s |
| Mean response latency | 0.0435 ms |
| P95 response latency | 0.054 ms |

The latency experiment uses five warm-up conversations and 30 measured repetitions of the four-turn missing-information scenario (120 timed responses, batch size 1). Timing covers the local dialogue engine and excludes notebook/terminal interaction, network and initialization. The results characterize the defined synthetic test workload, not general natural-language accuracy.

Detailed methodology, test results and transcripts are available in the [technical documentation](REPORT_OUTLINE.md). Execution evidence is recorded in the [demonstration notebook](Group2_Demo.ipynb), [test log](test_results.txt) and [evaluation log](evaluation_results.txt).

## Group members and module allocation

| Student | Registration number | Technical module |
|---|---|---|
| Sriviveka S | 2025AA05045 | NLU and application integration (`nlu.py`, `app.py`, `validation.py`) |
| Rajeev Singla | 2025AA05107 | Dialogue management (`dialogue.py`, `state.py`) |
| Akanksha Shrivastava | 2025AB05116 | Referral and appointment scheduling (`backend.py`, `data/`) |
| Binaya Kumar Lenka | 2025AA05747 | Evaluation and testing (`evaluate.py`) |

The table describes the module allocation; individual implementation evidence is represented by the repository history and the demonstration.

## Limitations and future work

The Phase I application uses fixed English aliases, deterministic dialogue rules, synthetic appointment dates and process-local state. It does not support general free-form language understanding, real appointment booking or persistent storage. Phase II will extend the same application with richer language interpretation, retrieval from a mock clinic guide, persistent state and broader evaluation.

## References and acknowledgement

- BITS Pilani WILP, *Assignment 1 — Conversational AI: Build and Evaluate a Task-Oriented Conversational AI System — Phase I*, Group 2.
- [Python standard library documentation](https://docs.python.org/3/library/).

Generative AI (ChatGPT) was used to assist with code development, testing and technical documentation. The application was executed and evaluated in BITS Prayogshala.
