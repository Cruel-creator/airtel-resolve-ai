# Airtel Resolve AI
Aisha is a voice agent for "my internet is not working" calls, built on Bolna for the Mesa School MRS 4 assessment. **Educational simulation with a mock API and mock data. Not affiliated with or endorsed by Airtel.**

## Status
| Part | Status |
|---|---|
| Prompt, four tool files, 42 test scenarios | Built, local checks pass |
| Mesa API contract | Checked directly, 18 of 18 as documented |
| Bolna agent | Built, four tools connected |
| Bolna tests | 4 logged, 1 passed so far. See the [test log](evals/test-log.csv) |
| Reply time | 1.7 s median, 2.9 s worst, from 2 call recordings |
| Real cost per call | Not measured yet |
| Transfer Call | Added, not tested yet |
| Notification | No endpoint in the case study |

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
