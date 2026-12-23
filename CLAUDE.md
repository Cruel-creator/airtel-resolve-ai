Mesa MRS 4 voice agent on Bolna. The Airtel case study is the source of truth for API and flow.
- Never commit keys; use `<MESA_CLASS_KEY>`. Run `node scripts/validate-submission.mjs` before each commit.
- Edit tools in `tools/build-tools.py`, scenarios in `evals/build-evals.py`, slides in `presentation/build-deck.py`, then rerun.
- Never record a test as passed without a real Bolna call. Label every estimate.
