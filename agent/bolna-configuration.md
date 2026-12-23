# Bolna setup, in order
Save after every change. Labels can differ slightly in your Bolna version.

1. **Agent:** name `Airtel Resolve AI`. Paste `welcome-message.txt`, then `system-prompt.txt`. Turn on hangup by prompt and paste `hangup-prompt.txt`.
2. **LLM:** GPT-4.1 mini if offered. Temperature **0.1 to 0.2** (0.3 is the upper limit; tool calls need consistency). Max tokens 300.
3. **Languages and voice:** English and Hindi. Try Deepgram for English and Sarvam for Hindi. Choose the voice that reads digits most clearly.
4. **Engine:** endpointing **start at 700 ms**, not 250. Callers pause between digits, and a short setting cuts numbers in half. Lower it only if digit tests still pass. Words before interruption: 2. Silence hangup: at least 60 seconds, because callers go and check a cable.
5. **Tools:** Write manually (custom function). Paste each JSON from `tools/`. Replace `<MESA_CLASS_KEY>` with the class key from the case study, only inside Bolna.
6. **Transfer Call:** add the tool with the number the instructor gives you. Description: "Use when the caller asks for a human, verification fails twice, a tool fails twice, or you cannot help. Say the two-sentence summary first."
7. **Test in Chat first**, scenarios T01 to T06. Then use Web Call. Read each tool call in Call History.

## If something breaks
| Symptom | Likely cause |
|---|---|
| UNAUTHORIZED | Key placeholder not replaced, or `Bearer ` missing |
| NOT_FOUND | Tool URL has a typo |
| Tool never runs | Tool not saved, or two tools share a name |
| Digits cut off | Raise endpointing |
| Custom header rejected | Set `headers` to `{}`. The header only makes errors easier to read |
| Transfer fails on a web call | Check whether the web channel supports transfer; test by phone |
