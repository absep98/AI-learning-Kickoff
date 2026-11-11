# Learning Scorecard

Maintained by Claude (instructor/evaluator). Scoring: 0 = wrong/blank, 1 = partial or shaky, 2 = correct and clear.
Rules live in `AGENTS.md` under "Instructor & Evaluator Role".

## Revision list (topics scoring below 2, oldest first)

- Day 45: `tool_call_id` identifies a request and `run_tool` never sees it; validation vs id matching guard different things (2026-11-11).
- Day 44: why the model's own `tool_calls` message must be in call 2 (stateless API; the tool result's id points at nothing); `arguments` is a JSON string read with `json.loads` (2026-11-09).
- Embedding model change: threshold is tied to one model's distance scale (same dimension can still be incompatible); mixed up vector length (768) with chunk count (799) and named Groq as an embedding model (2026-11-10).
- Day 43 tool calling: the `model_plan_action` fallback covers an unusable reply or API error, not "no matching desk"; `json.loads` (not string slicing) for `arguments`; why a structured field is safer than text (2026-11-06).
- Same-model rule for embeddings: the same-dimension, different-model case (silent wrong answers) was missed (2026-10-27).
- Day 37 cache poisoning: why mutating a returned dict corrupts the cache; `dict(b)` copies (shallow) (2026-10-28).
- Eval design: judge whether the answer is truly correct before editing the keyword; loosening criteria risks passing wrong answers (2026-10-28).
- Provenance: wrong source label when the content came from model memory; the quote check proves existence, not support (2026-10-30).
- Strings are immutable: methods return new strings (2026-10-30).
- Empty-string trap: `"" in text` is True, so an empty quote passes a substring check (fails open) (2026-10-28).
- Relevance threshold is tied to one embedding model's distance scale; re-measure after switching models (2026-10-27).

## Eval log

| Date | Type (daily/weekly) | Topics | Scores | Gaps found | Next action |
| --- | --- | --- | --- | --- | --- |
| 2026-10-14 | setup | n/a | n/a | Baseline eval not yet run | Run first weekly eval |
| 2026-10-27 | daily (partial, 2 of 5 asked) | Day 40: same-model rule, threshold root cause | 1/2, 1/2 | Only named the loud dimension-mismatch case, missed the silent same-dimension failure. Said the threshold was lowered but not why a model switch invalidates it (threshold is model-specific) | Ask both again next session, then Q3-Q5 of the block (older-day MCQ + free, "what breaks") |
| 2026-10-28 | daily (Day 40 block, cont.) | Day 37 cache mutation (MCQ), Python reference vs copy | 1/2, 1/2 | MCQ right but could not explain why; reference half of `a = b` correct, did not say what `a = dict(b)` does (new independent dict, shallow copy) | Re-ask both next session; Q5 (what breaks / why this design) still owed |
| 2026-10-28 | daily (Day 41 block) | Day 41 eval re-run: app bug vs eval bug | 1/2 | Saw the keyword was too narrow and proposed more keywords, but did not first verify the answer was correct or name the risk of loosening criteria (passing wrong answers; Day 32 lesson) | Re-ask next session; Day 40 Q1-Q2 and Day 37/Python-reference rows still open |
| 2026-10-28 | daily (Day 42 block, partial 2 of 5) | Why threshold stopped World Cup but not LoRA; normalize + empty-quote check | 2/2, 1/2 | Normalize failure described as "false claims" (it is false rejections); missed that `"" in text` is True so an empty quote would pass (fails open) | Q3-Q5 owed (older-day MCQ + free, what-breaks); re-ask empty-string trap |
| 2026-10-30 | daily (Day 42 block, 5 questions incl. 3 owed) | Provenance / why prompts fail; verifier on irrelevant quote; `.lower()` immutability; `a = b` vs `dict(b)`; answer-vs-quote check | 1/2, 0/2, 1/2, 2/2, 2/2 | Gave the conclusion but not the why (provenance); predicted False for a real-but-irrelevant quote; MCQ right without naming immutability | Re-ask provenance and what `quote_in_context` proves vs does not prove next session; Day 37 reference row nearly closed |
| 2026-11-06 | daily (Day 43, in-session questions; revision block deferred by owner) | Planner fallback; why structured args are safer; how to read `arguments`; eval keyword loosening | 1/2, 1/2 (parameters part 2/2), 1/2, no answer | Fallback described as "no matching desk"; said "process the string" instead of `json.loads`; loosening-a-keyword vs loosening-a-threshold explanation needed re-teaching | Next session: run the 5-question block first (open mistakes-log rows + Day 43 round trip) |
| 2026-11-10 | daily (Day 44, partial: 2 of 5 + 1 asked, Q3 deferred by owner) | Day 43 `tool_calls`/`arguments`; why call 2 includes the model's tool_calls message; threshold after an embedding model switch; Day 38 rate limit count | 1/2, 1/2, 1/2, 2/2 | Said arguments are 'taken as required' (no `json.loads`, no why-string); knew the id matters but not statelessness; threshold answer blamed vector length and mixed up 768/799 and Groq/embeddings; rate-limit count now correct (first correct answer) | Re-ask first next session: why validate tool name and arguments in code (Q3, owed); statelessness; threshold scale |
| 2026-11-11 | daily (Day 45, in-session; formal revision block not yet run) | Why validate tool name and arguments in code; what `tool_call_id` does | 1/2, 1/2 | Right idea on validation but said the function takes a string, said bad input gives a weird answer (it crashes), missed the worst case (powerful tools, injected calls); said `run_tool` would catch a wrong id (it never sees it) | Run the 5-question block first next session |
