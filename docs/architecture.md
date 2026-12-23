# Architecture
## Voice pipeline (this build)
```mermaid
flowchart LR
 A[Caller] --> B[Speech to text] --> C[LLM with prompt] --> D[Text to speech] --> A
 C <--> E[Bolna custom functions] <--> F[Mesa Sandbox API]
 C --> G[Transfer Call] --> H[Human]
```
## Decisions
```mermaid
flowchart TD
 V[verify_account] -->|fails twice| H[Summary, then human]
 V -->|verified| D{Data left?}
 D -->|0| R[Say used up, offer human]
 D -->|yes| O{check_outage}
 O -->|outage| E[Say cause and fix time]
 O -->|no outage| L{run_line_test}
 L -->|fault| S[Self-fix step] -->|works| Z[Close]
 S -->|still down| T[Read summary]
 L -->|ok, still down| T
 E -->|caller asks| T
 T -->|clear yes| K[raise_ticket, read ID slowly]
 T -->|no| Z
```
## Error recovery
```mermaid
flowchart LR
 X[Tool error] --> Q{Is it raise_ticket?}
 Q -->|yes| N[Never retry] --> H[Human]
 Q -->|no| Y[Retry once, except 401] -->|fails again| H
```
## Proposed for production, not built
A server between Bolna and Airtel systems that enforces verification and consent, adds a unique key per ticket request, logs with personal data masked, keeps data in India, and switches to backup speech and language providers.
