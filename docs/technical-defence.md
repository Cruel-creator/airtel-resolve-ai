# Technical defence
Say it in your own words. "Prompt rule" means the model is told to, not forced to.

1. **Why Bolna?** Required by the exam. It also handles speech, tools, transfer and call logs in one place.
2. **Why a chained pipeline?** Each step can be read, measured and swapped.
3. **Why not speech-to-speech?** It can sound smoother, but it is harder to inspect, and tool accuracy matters more here.
4. **Why this model?** Small and fast, with reliable tool calls. The job is following steps, not deep reasoning.
5. **Why this speech recogniser?** Chosen for Indian English, Hindi and digits. State what your tests showed.
6. **Why this voice?** The clearest at reading digits. State which two you compared.
7. **Language switching?** The recogniser handles both languages, and the prompt tells the model to follow the caller.
8. **How does a tool call work?** The model outputs a tool name and values. Bolna sends the HTTP request. The JSON result goes back to the model, which speaks.
9. **How is the right tool picked?** From each tool's description, which says when to call it, plus the order in the prompt.
10. **GET or POST?** GET reads: account and outage. POST sends a body to run a test or create something.
11. **Hallucination?** Facts only from tool results, low temperature, a failure line. Prompt rule, checked by tests.
12. **Customer data?** Nothing before verification, no digits in summaries. Wrong digits return no data from the API.
13. **Unauthorised tickets?** Summary, question, clear yes. Prompt rule; production needs a server check.
14. **API timeout?** One retry for checks, then a human.
15. **Ticket created but the reply is lost?** No retry. She says she cannot confirm it and hands over.
16. **Duplicate tickets?** She repeats the first ID. The case study says the ID depends on the summary, so a second call could give a different ID.
17. **LLM fails?** No failover in this build. Production needs a second model.
18. **Speech recognition fails?** She asks for the unclear part again. No backup provider here.
19. **Voice fails?** The caller would hear silence. Production needs a backup voice.
20. **Measured latency?** Fill from Call History. The API alone took 294 ms median and 485 ms worst over 18 direct calls.
21. **What takes longest?** Answer from Call History, not a guess.
22. **Task success?** The correct end state for the case: fix time told, data told, self-fix worked, ticket raised, or warm transfer.
23. **What failed first?** Fill in after testing. Be specific.
24. **Limits?** Prompt-only consent, mock data, no failover, no notification endpoint, small test sample.
25. **10,000 calls a day?** At 3.5 minutes that averages about 24 calls at once. Peaks could be several times higher, so I would load test for 100 or more.
26. **Concurrency?** Reserve provider capacity, queue overflow, route the excess to humans.
27. **Data residency?** Not guaranteed here. Production needs India-hosted providers and contracts that say so.
28. **Cost per call?** About Rs 22 in the base estimate: 3.5 minutes at Rs 6.33. Replace with the real figure.
29. **Why buy?** 23.5% saving in the base case. The conservative case loses money, so pilot first.
30. **Improve first?** Server-side consent and verification, then failover, then a larger Hindi test set.
