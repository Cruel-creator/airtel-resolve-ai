# Airtel Resolve AI
Aisha is a voice agent for "my internet is not working" calls, built on Bolna for the Mesa School MRS 4 assessment. **Educational simulation with a mock API and mock data. Not affiliated with or endorsed by Airtel.**

## Status
| Part | Status |
|---|---|
| Prompt, four tool files, 42 test scenarios | Built, local checks pass |
| Mesa API contract | Checked directly, 18 of 18 as documented |
| Bolna setup, live calls, latency, real cost | **Not done yet** |
| Transfer number, notification endpoint | Waiting on the instructor |

## Setup
1. Follow [agent/bolna-configuration.md](agent/bolna-configuration.md).
2. Replace `<MESA_CLASS_KEY>` inside Bolna only.
3. Run the scenarios in [evals/evaluation-set.csv](evals/evaluation-set.csv) and log them in [evals/test-log.csv](evals/test-log.csv).

## Checks
```
node scripts/validate-tools.mjs
node scripts/validate-guardrails.mjs
node scripts/calculate-metrics.mjs
node scripts/calculate-business-case.mjs
node scripts/validate-submission.mjs
```
## Read next
[Prompt](agent/system-prompt.txt) · [Tools](tools/) · [Architecture](docs/architecture.md) · [Test log](evals/test-log.csv) · [One-pager](docs/one-pager.md) · [Requirements](docs/requirements-matrix.md) · [Pitch deck](presentation/airtel-resolve-ai-pitch.pptx) · [ROI model](business/airtel-roi-model.xlsx)
