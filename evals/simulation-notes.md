# Prompt simulation, 23 December 2026
**SIMULATED. Not Bolna calls, not counted in the test log or pass rate.** A stand-in language model played both Aisha and the caller in text, with live calls to the Mesa mock API. No speech, no latency, not the Bolna model.

Scenarios run: T01, T02, T03, T04, T05, T06, T07, T08, T10, T11, T12, T14, T25, T27, T28, T33.

| Found | Change to the prompt |
|---|---|
| T25: after "Yes... wait, no, leave it", Aisha asked again | A no after a yes ends the ticket step |
| "Still down" after the self-fix did not clearly lead to a ticket | Now goes to TICKET |
| UNAUTHORIZED had no wording and clashed with the retry rule | Own line, no retry, on any tool |
| Dash in the ticket ID read two ways | Dash is left out |

In T02 and T10 the simulator made extra tool calls by mistake and reported them. Both need a real check.
