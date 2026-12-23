# Airtel Resolve AI: one page
**Problem:** "My internet is not working" calls often have a simple cause, but a person still verifies, checks and logs each one.
**Solution:** Aisha verifies the caller, checks data, outage and line in order, gives one next step, and raises a ticket only after a clear yes. English, Hindi and Hinglish.
**Architecture:** speech to text, language model, text to speech, run by Bolna. Four custom functions call the Mesa Sandbox API. Transfer Call reaches a human.
**Guardrails:** verify first, facts only from tools, no ticket retry, no sensitive data requests. Most are prompt rules, not technical locks.

| Measure | Result |
|---|---|
| Bolna tests passed / run | 1 of 4 so far |
| Reply time, median / worst | 1.7 s / 2.9 s, from 2 call recordings (7 replies) |
| Actual cost per call | Not measured (estimate Rs 22) |
| API contract check, outside the agent | 18 of 18; 294 ms median, 485 ms worst |

**Business case (estimates):** base case saves Rs 37.4 lakh a month (23.5%). Break-even needs 22.3% containment. The conservative case loses Rs 28.6 lakh a month.
**Limits:** mock data, no backup providers, no notification endpoint supplied, small sample.
**Next:** four-week pilot with a go or no-go rule.

## Files in this folder
[One-pager document](one-pager.docx) · [Prompt](system-prompt.txt) · [Tool JSON](tools/) · [Call log](call-log.csv) · [Test log](test-log.csv) · [Pitch deck](../presentation/airtel-resolve-ai-pitch.pptx) · [How reply time was measured](../evals/latency-from-recordings.md)

The class key is replaced with `<MESA_CLASS_KEY>` in the tool files.
