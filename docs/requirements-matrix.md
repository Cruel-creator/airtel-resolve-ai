# Requirements matrix
Sources read: **CS** Airtel case study (32 pages), **EG** Exam Guidelines, **AB** Assessment Brief. **Not read:** the two Voice Sprint decks and the Bolna Tutorial; the files were not available in this workspace.
Status: DONE (checked locally), READY (built, needs Bolna), TO DO, BLOCKED.

| ID | Requirement | Source | Must | Built in | Check | Status |
|---|---|---|---|---|---|---|
| R01 | Verify with mobile and last 4 | CS p3 | Yes | Prompt, verify_account | T01, T04 | READY |
| R02 | Ticket only after a clear yes | CS p3, p14 | Yes | Prompt | T01, T06, T22, T24, T25 | READY |
| R03 | Read ticket ID one character at a time | CS p3 | Yes | Prompt | T01, T12 | READY |
| R04 | Never invent data | CS p3 | Yes | Prompt | T10, T27 to T31 | READY |
| R05 | Transfer: on request, 2 failed verifications, 2 tool failures | CS p3 | Yes | Prompt, Transfer Call | T04, T05, T07, T10 | BLOCKED: needs number |
| R06 | Zero data: no line test, offer human | CS p4 | Yes | Prompt | T03 | READY |
| R07 | Outage: cause and time, no line test, no ticket unless asked | CS p4 | Yes | Prompt | T02, T34 | READY |
| R08 | Fault: self-fix, then ticket at recommended priority | CS p4 | Yes | Prompt | T01 | READY |
| R09 | Four tools match the API | CS p5 to p20 | Yes | tools/ | validate-tools.mjs, api-contract-results.md | DONE |
| R10 | Filler line for each tool | AB, CS | Yes | pre_call_message | validate-tools.mjs | DONE |
| R11 | Run 12 official scenarios | CS p23, p24 | Yes | evals/ | test-log.csv | TO DO |
| R12 | Test log of 10 or more | AB | Yes | evals/test-log.csv | calculate-metrics.mjs | TO DO |
| R13 | One action outside the call | AB | Unclear | - | T39 | BLOCKED: no endpoint in CS |
| R14 | Pitch deck, 10 slides, 12 at most | CS p28, p29 | Yes | presentation/ | Rendered and viewed | DONE, preliminary |
| R15 | Latency median and worst, cost per call | AB, CS p29 | Yes | Metrics script | Call History | TO DO |
| R16 | Numbers sourced or marked estimate | CS p28 | Yes | assumptions.csv | Read-through | DONE |
| R17 | Public GitHub repo | EG | Yes | This repo | Private window | TO DO: switch to public |
| R18 | Keys never in GitHub | EG, CS p27 | Yes | Placeholders | validate-submission.mjs | DONE |
| R19 | Claude conversation history | AB, EG | Yes | - | Private window | TO DO |

## Conflicts between documents
| Topic | Difference | Decision |
|---|---|---|
| Notification | AB requires it; CS has no endpoint | Ask the instructor |
| Submission | CS says a sheet; the exam email says a form | Use the form |
| Grading | AB and CS use different points | Follow CS |
| Bolna key | CS says paste it only in the submission | Form only |
| raise_ticket description | CS wording also covers a caller asking for a human | Narrowed, so a human request goes to Transfer Call |
