# Technical documentation — Specialist Referral Scheduling Assistant

**BITS Pilani WILP | S1-26_AIMLCZG521 | Group 02 | Assignment 1 — Phase I**

## Abstract

The Specialist Referral Scheduling Assistant implements a task-oriented conversational workflow for simulated specialist appointments. The system gathers a referral code, medical specialty and preferred location across conversation turns, validates their consistency, retrieves available appointment slots and suggests alternatives when the preferred location is unavailable. The implementation uses deterministic natural-language understanding (NLU), session-specific dialogue state, a synthetic JSON-based backend and explicit booking confirmation. Evaluation in BITS Prayogshala on 8 December 2026 resulted in five successful functional scenarios, two successful negative scenarios, 24 successful conversation turns and 15 passing automated tests. Mean and P95 local response latency were 0.0435 ms and 0.054 ms respectively.

## D1 — Problem definition and use cases

### Problem and scope

Specialist referral scheduling requires users to provide several related details and identify a suitable appointment. A conversational interface can reduce repetitive form entry by collecting missing information progressively, remembering previous choices and presenting alternative locations when a requested location is unavailable.

Target users are individuals interacting with a simulated referral scheduling service. The expected benefit is a straightforward and consistent booking workflow. The implementation covers cardiology, dermatology and neurology at three mock Bengaluru locations. It does not diagnose conditions, process real patient records or create real appointments.

### Functional requirements and objectives

| Requirement | Description |
|---|---|
| FR1 | Recognize booking-related input and extract referral code, specialty and location. |
| FR2 | Maintain conversation context and request missing information. |
| FR3 | Validate referral existence and specialty consistency. |
| FR4 | Retrieve available appointments and suggest alternatives. |
| FR5 | Apply corrections and invalidate outdated appointment offers. |
| FR6 | Confirm a simulated reservation only upon a confirmation command and display booking status. |
| FR7 | Handle invalid or unsupported input without an incorrect reservation. |

The evaluation objectives are successful completion of all five defined functional scenarios, successful handling of two negative scenarios and measurement of local response latency. All three objectives were met for the defined test workload.

### Functional use cases

| ID | Scenario | Example input sequence | Measurable success criterion |
|---|---|---|---|
| UC01 | Complete booking | `Book cardiology REF-1001 central` → `confirm` → `status` | Slot S1 is offered and reference DEMO-S1 is returned on confirmation and status. |
| UC02 | Missing information | `I need a cardiologist` → `REF-1001` → `central` → `confirm` | Missing code and location are requested; previous specialty is retained and booking succeeds. |
| UC03 | Alternatives | `cardiology REF-1001 Whitefield` → `Jayanagar` → `confirm` | Alternatives are presented and DEMO-S2 is returned. |
| UC04 | Correction | `cardiology REF-1001 central` → `change location to Jayanagar` → `confirm` | The updated location is offered and DEMO-S2 is confirmed. |
| UC05 | Review before confirmation | `dermatologist REF-1002 Whitefield` → `status` → `show slots` → `confirm` | No booking exists before confirmation; DEMO-S3 is returned afterward. |

## D2 — Architecture and technical design

### Figure 1. Component architecture

```mermaid
flowchart TD
    U[User] --> I[CLI app.py or notebook]
    I --> D[Assistant.respond: dialogue.py]
    D --> V[validation.validate]
    D --> N[nlu.parse]
    D <--> S[state.State]
    D <--> B[backend.Backend]
    B <--> F[(referrals.json and appointments.json)]
    B <--> M[In-memory booked slots and used referrals]
    D --> R[Templated response]
    R --> I
    E[evaluate.py and automated tests] --> D
```

The interface accepts text and passes it to the dialogue manager. The manager validates the input, invokes the NLU parser and updates the current session state. The backend validates the referral-to-specialty relationship, retrieves available appointments and reserves the selected slot following confirmation. Responses are generated from deterministic templates.

### Figure 2. Dialogue and booking workflow

```mermaid
flowchart TD
    A[Receive message] --> B{Valid input?}
    B -- No --> C[Return validation message]
    B -- Yes --> D[Parse intent and entities]
    D --> E{Command or information?}
    E -- Help, status, reset or decline --> F[Handle command]
    E -- Confirm --> G{Pending offer?}
    G -- No --> H[Request appointment details]
    G -- Yes --> I[Revalidate and reserve]
    I --> J{Reservation successful?}
    J -- Yes --> K[Store and return booking reference]
    J -- No --> L[Return conflict message]
    E -- Collect or search --> M[Update state and clear outdated offer]
    M --> N{Referral exists and matches specialty?}
    N -- No --> O[Ask for missing or corrected details]
    N -- Yes --> P{Location known?}
    P -- No --> O
    P -- Yes --> Q[Retrieve available slots]
    Q --> R{Matching location?}
    R -- Yes --> S[Store offer and request confirmation]
    R -- No --> T[Suggest alternatives or report no availability]
```

The diagram summarizes the main flow. The implementation also handles unsupported and ambiguous input, already-confirmed sessions and basic validation errors.

### Technology selection and trade-offs

| Component | Technology | Justification and trade-off |
|---|---|---|
| Interface | Python CLI and Jupyter Notebook | Simple interactive deployment and reproducible demonstrations; no hosted web UI. |
| NLU | Regular expressions, alias dictionaries and command matching | Transparent, lightweight and deterministic; limited vocabulary and negation handling. |
| Dialogue state | Python dataclass | Explicit, inspectable slots for context retention; not persistent across process restarts. |
| Backend | JSON fixtures and Python objects | Easy to inspect and reproduce without infrastructure; not a live appointment service. |
| Reservation integrity | In-memory sets and `threading.Lock` | Prevents reuse within a shared backend process; not distributed concurrency control. |
| Evaluation | `unittest`, expected substring checks, high-resolution timer | Repeatable functional and performance measurements; not a semantic or broad language evaluation. |

A pre-trained model, quantization and inference framework are not applicable because this is a rule-based NLU system. The application runs locally in Python, with batch size 1 and no external runtime dependencies.

### Conversation memory

| State field | Purpose |
|---|---|
| `code` | Synthetic referral identifier. |
| `specialty` | Normalized specialist category. |
| `location` | Current preferred location. |
| `offer` | Identifier of the pending appointment. |
| `booking` | Confirmed simulated booking reference. |

Each assistant has its own `State` instance. Changing an extracted entity clears the previous appointment offer before a new search. Confirmation uses the currently stored referral, specialty, location and offer. A reset creates a new dialogue state without reversing existing backend reservations.

## D3 — Core implementation

### Repository and module interfaces

| Source file | Interface / implementation | Purpose |
|---|---|---|
| `app.py` | `main()` | Reads messages, calls the assistant and prints responses until `quit`. |
| `validation.py` | `validate(text)` | Rejects empty, non-string, oversized or control-character input. Returns an error or `None`. |
| `nlu.py` | `parse(text)`, `matches(text, aliases)` | Extracts command intent, normalized specialties, locations and referral codes; detects malformed codes. |
| `state.py` | `State` | Stores the five conversation fields independently per assistant. |
| `dialogue.py` | `Assistant.respond(text)` | Orchestrates state updates, clarification, correction, retrieval and booking responses. |
| `backend.py` | `Backend.valid`, `available`, `reserve`, `Slot.describe` | Validates referrals, searches available slots and atomically reserves a matching slot within one backend instance. |
| `evaluate.py` | `SCENARIOS`, `run_scenario`, `main` | Executes scenario turns, compares actual responses and measures latency. |
| `tests/test_system.py` | `ScenarioTests` | Executes scenario checks and regression tests. |
| `Group2_Demo.ipynb` | Notebook cells | Initializes the application, runs tests and demonstrates evaluation and interaction. |

### Synthetic data

`data/referrals.json` contains these mappings:

| Referral code | Specialty |
|---|---|
| REF-1001 | Cardiology |
| REF-1002 | Dermatology |
| REF-1003 | Neurology |

`data/appointments.json` defines the following illustrative inventory:

| Slot | Specialty | Location | Date and time |
|---|---|---|---|
| S1 | Cardiology | Bengaluru Central | 18 Dec 2026, 10:00 AM |
| S2 | Cardiology | Jayanagar | 19 Dec 2026, 11:00 AM |
| S3 | Dermatology | Whitefield | 18 Dec 2026, 02:00 PM |
| S4 | Neurology | Jayanagar | 20 Dec 2026, 09:00 AM |

### Execution

The application was initialized and evaluated in BITS Prayogshala using Python 3.12.3. It can also be started from the project directory with:

```bash
python app.py
python -m unittest discover -s tests -v
python evaluate.py
```

The executed [Jupyter notebook](Group2_Demo.ipynb) contains the interactive implementation evidence. The [evaluation log](evaluation_results.txt) records the actual scenario outputs, and the [test log](test_results.txt) records automated test execution. The conversation transcripts below reproduce the reported lab outputs. An additional live interactive conversation returned the simulated reference `DEMO-S2`.

## D4 — Testing, evaluation and limitations

### Scenario test results

| ID | Expected outcome | Actual outcome | Passed turns | Result |
|---|---|---|---:|---|
| UC01 | Retrieve slot, confirm and show reference | Slot S1 offered; DEMO-S1 confirmed and returned on status | 3/3 | PASS |
| UC02 | Request missing fields and complete booking | Referral and location requested; DEMO-S1 confirmed | 4/4 | PASS |
| UC03 | Offer alternatives and book selected location | Central and Jayanagar offered; DEMO-S2 confirmed | 3/3 | PASS |
| UC04 | Apply location correction | Jayanagar selected; DEMO-S2 confirmed | 3/3 | PASS |
| UC05 | No booking before confirmation | Status initially unconfirmed; DEMO-S3 confirmed after review | 4/4 | PASS |
| TC06 | Reject invalid referral and recover | REF-9999 rejected; confirmation blocked; valid offer retrieved after correction | 3/3 | PASS |
| TC07 | Handle unsupported specialty and recover | Supported specialties displayed; neurology offer retrieved | 4/4 | PASS |
| **Total** | | | **24/24** | **PASS** |

### Automated regression tests

| Test | Coverage | Result |
|---|---|---|
| T01 | Successful booking | PASS |
| T02 | Missing fields | PASS |
| T03 | Alternative slots | PASS |
| T04 | Location correction | PASS |
| T05 | Review before confirmation | PASS |
| T06 | Invalid referral | PASS |
| T07 | Unsupported specialty | PASS |
| T08 | Session isolation | PASS |
| T09 | Conflicting reservations | PASS |
| T10 | Referral-specialty mismatch and correction | PASS |
| T11 | Empty input | PASS |
| T12 | Specialty alias recognition | PASS |
| T13 | Reset behavior | PASS |
| T14 | Declined offer | PASS |
| T15 | Unknown correction | PASS |

All 15 tests passed in 0.032 seconds. No failures or errors were reported by the executed suite.

### Reproducible evaluation methodology

The evaluator creates a fresh assistant for every scenario. A turn passes when the expected text fragment is present in the actual response; a scenario passes when all its turns pass. Functional task success considers UC01–UC05, while the overall scenario pass rate includes the two negative scenarios. The test suite supplements these comparisons with state and conflict assertions.

Latency is measured using `time.perf_counter_ns()` around `Assistant.respond`. Five four-turn warm-up conversations are excluded. The same four-turn UC02 workload is repeated for 30 measured conversations, producing 120 response times. Mean latency is the arithmetic average; P95 uses the nearest-rank value of the sorted response times. Initialization, input entry, output rendering and network latency are excluded.

| Configuration or metric | Observed value |
|---|---|
| Environment | BITS Prayogshala |
| Execution date | 8 December 2026 |
| Python | 3.12.3 |
| Platform | Linux-6.8.0-138-generic-x86_64-with-glibc2.39 |
| Batch size | 1 |
| Warm-up conversations | 5 |
| Measured conversations | 30 |
| Timed response turns | 120 |
| Functional task success | 5 / 5 × 100 = 100% |
| Scenario pass rate | 7 / 7 × 100 = 100% |
| Turn pass rate | 24 / 24 × 100 = 100% |
| Automated test pass rate | 15 / 15 × 100 = 100% |
| Test suite runtime | 0.032 s |
| Mean response latency | 0.0435 ms |
| P95 response latency | 0.054 ms |

The measurements demonstrate correctness and responsiveness on the predefined synthetic workload. They do not establish general NLU accuracy or production-scale performance. No failures were observed in the executed tests; untested language patterns and deployment conditions remain limitations.

### Actual conversation transcripts

#### UC01 Complete booking

```text
User: Book cardiology REF-1001 central
Expected: Available:
Bot: Available: Bengaluru Central on 18 Dec 2026, 10:00 AM. Type confirm to simulate booking.
Result: PASS
User: confirm
Expected: DEMO-S1
Bot: Simulated appointment confirmed. Booking reference: DEMO-S1.
Result: PASS
User: status
Expected: DEMO-S1
Bot: Simulated booking: DEMO-S1
Result: PASS
```

#### UC02 Missing fields

```text
User: I need a cardiologist
Expected: referral code
Bot: Please enter your synthetic referral code (format REF-1001).
Result: PASS
User: REF-1001
Expected: Which location
Bot: Referral matches specialty. Which location? Bengaluru Central, Whitefield, Jayanagar.
Result: PASS
User: central
Expected: Available:
Bot: Available: Bengaluru Central on 18 Dec 2026, 10:00 AM. Type confirm to simulate booking.
Result: PASS
User: confirm
Expected: DEMO-S1
Bot: Simulated appointment confirmed. Booking reference: DEMO-S1.
Result: PASS
```

#### UC03 Alternatives

```text
User: cardiology REF-1001 Whitefield
Expected: Alternatives:
Bot: No slots at Whitefield. Alternatives: Bengaluru Central on 18 Dec 2026, 10:00 AM; Jayanagar on 19 Dec 2026, 11:00 AM. Enter an alternative location.
Result: PASS
User: Jayanagar
Expected: Available:
Bot: Available: Jayanagar on 19 Dec 2026, 11:00 AM. Type confirm to simulate booking.
Result: PASS
User: confirm
Expected: DEMO-S2
Bot: Simulated appointment confirmed. Booking reference: DEMO-S2.
Result: PASS
```

#### UC04 Correction

```text
User: cardiology REF-1001 central
Expected: Bengaluru Central
Bot: Available: Bengaluru Central on 18 Dec 2026, 10:00 AM. Type confirm to simulate booking.
Result: PASS
User: change location to Jayanagar
Expected: Jayanagar
Bot: Available: Jayanagar on 19 Dec 2026, 11:00 AM. Type confirm to simulate booking.
Result: PASS
User: confirm
Expected: DEMO-S2
Bot: Simulated appointment confirmed. Booking reference: DEMO-S2.
Result: PASS
```

#### UC05 Review before confirmation

```text
User: dermatologist REF-1002 Whitefield
Expected: Available:
Bot: Available: Whitefield on 18 Dec 2026, 02:00 PM. Type confirm to simulate booking.
Result: PASS
User: status
Expected: No confirmed
Bot: No confirmed booking in this conversation.
Result: PASS
User: show slots
Expected: Available:
Bot: Available: Whitefield on 18 Dec 2026, 02:00 PM. Type confirm to simulate booking.
Result: PASS
User: confirm
Expected: DEMO-S3
Bot: Simulated appointment confirmed. Booking reference: DEMO-S3.
Result: PASS
```

#### TC06 Invalid referral

```text
User: cardiology REF-9999 central
Expected: Invalid referral
Bot: Invalid referral code. Please enter a valid synthetic referral.
Result: PASS
User: confirm
Expected: No appointment
Bot: No appointment is offered yet. Provide referral details or show slots first.
Result: PASS
User: REF-1001
Expected: Available:
Bot: Available: Bengaluru Central on 18 Dec 2026, 10:00 AM. Type confirm to simulate booking.
Result: PASS
```

#### TC07 Unsupported specialty

```text
User: oncology
Expected: Supported specialties
Bot: I did not understand. Supported specialties: cardiology, dermatology, neurology. Locations: Bengaluru Central, Whitefield, Jayanagar.
Result: PASS
User: REF-1003
Expected: Which specialty
Bot: Which specialty? cardiology, dermatology, neurology.
Result: PASS
User: neurologist
Expected: Which location
Bot: Referral matches specialty. Which location? Bengaluru Central, Whitefield, Jayanagar.
Result: PASS
User: Jayanagar
Expected: Available:
Bot: Available: Jayanagar on 20 Dec 2026, 09:00 AM. Type confirm to simulate booking.
Result: PASS
```

### Limitations and Phase II extension

Phase I supports a restricted English vocabulary and exact commands. It does not robustly interpret negation or unrestricted natural language. Appointment dates are synthetic and fixed; state and reservations are process-local. There is no external hospital integration or real patient data. Expected-substring tests are intentionally lightweight and do not cover every possible response or paraphrase.

Phase II will extend the same project with richer NLU, retrieval over a mock clinic guide, persistent state, improved ambiguity handling and expanded functional and performance evaluation. These are future enhancements rather than implemented Phase I features.

## D5 — Team and individual technical modules

| Student | Registration number | Allocated module | Source files |
|---|---|---|---|
| Sriviveka S | 2025AA05045 | NLU and application integration | `nlu.py`, `app.py`, `validation.py` |
| Rajeev Singla | 2025AA05107 | Dialogue management | `dialogue.py`, `state.py` |
| Akanksha Shrivastava | 2025AB05116 | Referral and appointment scheduling | `backend.py`, `data/referrals.json`, `data/appointments.json` |
| Binaya Kumar Lenka | 2025AA05747 | Evaluation and testing | `evaluate.py` |

Architecture, testing, documentation and demonstration are shared project responsibilities. The allocation above identifies the technical modules; completed individual contributions are evidenced separately through actual repository commits and the recorded demonstration. Individual commit links, technical challenges and video timestamps are not yet available for this documentation version.

## Project resources

- [GitHub repository](https://github.com/madcodedog/specialist-referral-scheduling-assistant)
- [Execution notebook](Group2_Demo.ipynb)
- [Automated test results](test_results.txt)
- [Scenario transcripts and performance results](evaluation_results.txt)
- [Setup and execution instructions](README.md)

## References and acknowledgement

1. BITS Pilani WILP, *Assignment 1 — Conversational AI: Build and Evaluate a Task-Oriented Conversational AI System — Phase I*, Group 2.
2. Python Software Foundation, [Python standard library documentation](https://docs.python.org/3/library/).
3. Python Software Foundation, [Regular expression operations](https://docs.python.org/3/library/re.html), [Data classes](https://docs.python.org/3/library/dataclasses.html), [Unit testing](https://docs.python.org/3/library/unittest.html), [Time access and conversions](https://docs.python.org/3/library/time.html).

Generative AI (ChatGPT) was used to assist with code development, testing and technical documentation. The application was executed and evaluated in BITS Prayogshala.
