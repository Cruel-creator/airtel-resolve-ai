# Policies: language, errors, transfer, and what is really enforced
**Language:** starts in English, follows the caller into Hindi or Hinglish. IDs, dates and times never change.

| Failure | Retry | What the caller hears |
|---|---|---|
| 401 | No | Offer a specialist |
| 404 account not found | One corrected number | Then a human |
| 404 NOT_FOUND, 500, timeout on a check | Once | Then a human |
| 422 | Ask again only if the caller's detail was unclear | Then a human |
| 503 pack not released | No | Developer waits; the tool stays unchanged |
| Any unclear result on raise_ticket | **Never** | Cannot confirm the ticket; human |

**Transfer:** on request at any stage, after two failed verifications, after two tool failures, or outside scope. A two-sentence summary comes first, with no verification digits.

| Control | Enforced by |
|---|---|
| Valid pincode, issue and priority values | Mesa API (returns 422) |
| Wrong last 4 digits give no account data | Mesa API |
| Verify before other tools, consent, no duplicate ticket, one retry | **Prompt only** |
| No invented facts, prompt-injection resistance | **Prompt only** |

The line-test and ticket endpoints take only a mobile number, so skipping verification is prevented by the prompt, not by the API.
