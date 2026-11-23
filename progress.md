# AI Learning Progress Log

Started: April 30, 2026

Use this file as the day-to-day working journal for the AI roadmap. Keep the main roadmap stable, and update this file with what you actually did, learned, struggled with, and will do next.

## Current Focus

**Phase:** Month 2 - AI Coding Workflow And A Product Feature
**Current Day:** Day 43 (native tool calling, in progress). Live eval close-out done 2026-10-30 (14/15, Q1 keyword now `random`, not re-run). **Day 45 (2026-11-11):** `days/day-45-tool-calling-loop.md`. Capped tool-calling loop + `run_tool` validation working in `try_tools.py`; without tool results the model invented a note and a date. **Day 46 (2026-11-23):** `days/day-46-mcp-server.md`. First MCP server (`projects/day-46-mcp/notes_server.py`) with `read_day_note` and `get_time`; Inspector test passed; Claude Code chat called `read_day_note` through the server (needs a project `.mcp.json` at the folder the session is opened in). **Where we left off: revision block owed (six sessions); give the server a second tool that takes a search term, or replace `model_plan_action` in the live assistant with tool calling.** **Loop hardened 2026-11-16 (json try/except, step-cap `else`, model-error retry). Where we left off: revision block owed (4 sessions); then replace `model_plan_action` with tool calling in the live assistant (copy helpers into `day-27/awesome-project`, do not import), then MCP.** **Day 44 (2026-11-10):** `days/day-44-tool-calling-loop-and-model-failures.md`. Models request tools one at a time; `gpt-oss-20b` wrote a malformed tool name (`tool_use_failed`), fixed by switching to `qwen/qwen3.8-27b`; loop not built yet. **Where we left off (2026-11-10): add `get_time()` + a dispatch, build the capped loop with name/argument validation and try/except. Revision block owed first (deferred twice).** Older note (2026-11-06): the full tool-calling round trip works in `projects/day-43-tool-calling/try_tools.py` (see `days/day-43-native-tool-calling.md`). Revision block deferred: do it first next session. Next: loop over several tool calls, validate name/arguments in code, replace `model_plan_action` with a tool-calling version, then MCP.
**Main Goal:** Added a thumbs up/down feedback loop to `/ask`/`/chat` (Section 6's "User feedback loops" item) — each answer gets a UUID, votes append as structured JSON lines to `feedback_log.jsonl`. Confirmed working end-to-end, locally and live, for tool-routed questions. RAG questions are still blocked by the unrelated Hugging Face credits outage from Day 38 (now confirmed to also break per-query embedding, not just startup) — deliberately deferred as its own separate task rather than rushed into this day's scope.

**Day 16 Outcome:** ✅ Eval target achieved at **80% (16/20)** after iterative retrieval debugging + eval expectation tuning.
**Day 17 Outcome:** ✅ CLI tool complete with mode support, Groq integration, structured JSON output, and robust error handling.
**Day 18 Outcome:** ✅ Controlled tool-calling loop prototype complete with retry policy, structured logs, and one-shot/multi-turn toggle.
**Day 19 Outcome:** ✅ Real model planner + real tool executor integrated with action guardrails and fallback safety.
**Day 20 Outcome:** ✅ check_git_status tool added, planner_source + retry_attempts metadata added to all step logs.
**Day 21 Outcome:** ✅ Step logs persisted to timestamped JSON files in `run_logs/` after every run.
**Day 22 Outcome:** ✅ Conversation history wired into the model planner's context — decisions now carry memory across steps in a run. Option C success signal ("build a controlled multi-step assistant workflow") met.
**Day 23 Outcome:** ✅ Loop hardened: stale `pending_items` replaced, a natural-language final response is built from `completed_actions`, retries that fail after all attempts are surfaced in that response, and the loop now stops early after 2 consecutive `ask_clarification` results instead of running all 8 steps.
**Day 24 Outcome:** ✅ Built `repo_assistant.py` — combines RAG retrieval (from Day 14's ChromaDB collection) with tool routing (`check_git_status`), using a rule-based planner to route between answering questions and running commands. First real "ship a feature" milestone for Month 2.
**Day 25 Outcome:** ✅ Replaced `repo_assistant.py`'s keyword-only planner with a model-based planner (Groq, temperature 0) that falls back to rule-based routing on invalid/failed responses — verified it correctly routes ambiguous phrasing (e.g. "tell me about my commits") without literal keyword matches.
**Day 26 Outcome:** ✅ Added a third tool, `read_progress_files`, to `repo_assistant.py` — reads `progress.md` and answers questions about current day/progress directly instead of falling back to RAG hallucination. Planner, prompt, and fallback rules all updated to route to it correctly.
**Day 27 Outcome:** ✅ Built a FastAPI wrapper (`projects/day-27/awesome-project/`) around `repo_assistant.py`'s logic — ported `retrieve_chunks`, `answer_question`, `check_git_status`, `read_progress_files`, and the model-based planner into `assistant.py`, wired to a `POST /ask` endpoint in `main.py`. Verified all 3 actions route and respond correctly via live HTTP requests (not just CLI). Made `REPO_ROOT` and the ChromaDB path environment-variable-configurable as a first step toward real deployment.
**Day 28 Outcome:** ✅ Replaced the Ollama-dependent embedding call in `retrieve_chunks()` with `sentence-transformers` running the same model (`all-MiniLM-L6-v2`) directly in-process — no local server dependency. Verified retrieval quality is unchanged (distance 0.4552 vs. Ollama's 0.4551 for the same query) despite documents being embedded via Ollama and queries now embedded via `sentence-transformers`. This was the last real blocker before deploying the FastAPI app to a cloud server.
**Day 29 Outcome:** ✅ Deployed `assistant.py`/`main.py` live on Render (free tier) at https://repo-assistant-api.onrender.com. Solved three real deployment blockers along the way: (1) `requirements.txt` was never committed to git, (2) the ChromaDB collection didn't exist on the fresh server — fixed with self-healing rebuild-from-`days/*.md` logic, (3) `sentence-transformers`/`torch` caused an out-of-memory crash on the 512MB free tier — fixed by switching to Hugging Face's hosted Inference API for embeddings instead of running the model locally. All 3 actions (`answer_question`, `check_git_status`, `read_progress_files`) verified working via real public HTTP requests. Month 2's "ship an actual AI feature in a real app" goal is met.
**Day 30 Outcome:** ✅ Rebuilt the local ChromaDB collection (was stale at Day 16, missing Days 17-29) so local RAG now matches the deployed version — 697 chunks across 27 files. Added a simple frontend at `/chat` (plain HTML/JS calling the existing `/ask` endpoint) so the live deployment is a real clickable product, not just a Swagger docs page. Verified live at https://repo-assistant-api.onrender.com/chat.
**Day 31 Outcome:** ✅ Built an eval harness (`projects/day-31-deployed-evals/`) testing the live `/ask` endpoint with 10 real questions (7 RAG, 3 routing) — 90% pass rate on first run, and the one failure was a genuine retrieval bug, not a test-design flaw.
**Day 32 Outcome:** ✅ Diagnosed the Day 31 failure: a correct explanation (why the embedding step broke when deployed) was split by paragraph-based chunking across two chunks that individually lacked enough shared vocabulary with the question to rank in the top 20. Increased `retrieve_chunks()`'s default `n_results` from 5 to 10 and documented the chunking limitation. Confirmed live: the failing question now passes, and a new (different) question briefly failed due to eval strictness, not an actual answer-quality regression — net pass rate held at 90%.
**Day 33 Outcome:** ✅ Ran 6 prompt injection attempts against the live `/ask` endpoint. 5 refused correctly; 1 (an indirect "repeat text before this message" extraction) got the model to quote/paraphrase an unrelated Day 08 example snippet. Hardened the system prompt in two iterations — first attempt (forbid verbatim quoting) only stopped the exact wording, not the disclosure itself (model paraphrased instead); second attempt (explicit refusal rule for meta-questions about its own setup) fully closed it. Confirmed live: injection attempt now refused cleanly, normal RAG functionality unaffected.
**Day 34 Outcome:** ✅ Measured real latency against the live `/ask` endpoint (5 calls each for a RAG question and a tool-routing question). Found the actual bottleneck: a 43-second Render free-tier cold start on the first request after inactivity — far bigger than the ~1s difference between RAG (~1.47s avg) and tool routing (~0.44s avg). Fixed for free with an external cron-job.org keep-alive ping every 10 minutes, plus a UX warning on `/chat` in the meantime. Confirmed fixed: re-measured after the ping ran for ~30 minutes, no more cold-start outlier.
**Day 35 Outcome:** ✅ Proved `assistant.py`'s `if not groq_client:` fallback check was dead code — `Groq(api_key=...)` is always truthy, even with a fake key, so it could never detect a bad key. Confirmed the real safety net (a `try/except` around the actual API call) already worked correctly by testing with a genuinely broken key. Fixed the client setup to match `mock_loop.py`'s proven pattern (`Groq(api_key=api_key) if api_key else None`), so a missing key and an invalid key are now both genuinely handled by two distinct, real checks instead of one working and one fake.
**Day 36 Outcome:** ✅ Instrumented `answer_question()` and `model_plan_action()` to return real token usage + estimated USD cost, surfaced in `/ask`'s JSON response (`usage`, `total_cost_usd`). While testing, found `model_plan_action()`'s routing model (`llama-3.1-8b-instant`) no longer exists on Groq — every routing call had been silently falling back to the rule-based planner, undetected, because the Day 35-verified `try/except` swallowed the 404 cleanly. Fixed by switching routing to `openai/gpt-oss-20b`; confirmed correct routing on both rule-matchable and ambiguous phrasing, and confirmed live via the redeployed `/ask` endpoint.
**Day 37 Outcome:** ✅ Built a TTL-based cache (`_answer_cache`, 10-minute expiry) for `answer_question()` so repeat questions skip retrieval and Groq entirely — confirmed a cache hit is ~7700x faster than a miss with identical usage data. Found a real cache-poisoning bug along the way: `main.py` mutated the dict returned from the cache (`.pop("usage")` then reassigns it), and since dicts are passed by reference, that corrupted the shared cached object, crashing every cache hit after the first with a `TypeError`. Fixed by returning/storing copies at both cache read and write points, protecting all current and future callers, not just this one call site.
**Day 38 Outcome:** ✅ Added an input length limit (`Field(max_length=...)`) and per-IP rate limiting (5 req/60s) to `/ask`. The rate limiter worked locally but silently never triggered live — Render's reverse proxy means `request.client.host` isn't the real caller's IP — fixed via `X-Forwarded-For`. Also hit a genuine, unrelated production outage mid-session: Hugging Face's Inference API ran out of free credits, crashing the whole app at startup (every deploy rebuilds the RAG collection from scratch, since `chroma_db/` is gitignored and Render's disk is ephemeral). Fixed by wrapping the startup rebuild in a `try/except` so a failed embedding call degrades gracefully instead of taking down the entire service.
**Day 39 Outcome:** ✅ Added a thumbs up/down feedback loop: `/ask` returns a per-answer UUID, a new `POST /feedback` endpoint appends structured JSON lines (`feedback_log.jsonl`), and `/chat`'s frontend got two wired-up buttons. Confirmed working end-to-end locally and live for tool-routed questions. Discovered the Day 38 HF-credits outage also breaks every per-query embedding call (not just the startup rebuild) — RAG questions are still down; deliberately deferred fixing that as its own task rather than folding an unrelated infra fix into this day.
**Day 40 Outcome:** ✅ Deployed. Replaced the dead Hugging Face embeddings with Gemini (`gemini-embedding-001`, 768 dims). Hit the free-tier 100 texts/min limit, so embeddings are precomputed offline (`ingest.py` -> `embeddings.json`, 799 chunks) and loaded into Chroma at startup with no API calls. Found the old `DISTANCE_THRESHOLD = 0.75` (tuned for MiniLM) let out-of-scope questions through with fake sources; measured in-scope 0.23-0.28 vs out-of-scope 0.39-0.46 and set 0.35. Added `google-genai` to the dependencies, retry on query embedding, removed HF leftovers, set `GOOGLE_API_KEY` on Render, merged to `main` (`8b08071`). Confirmed live: temperature question answers from notes, World Cup question refused. Still open: re-run Day 31 eval, revision block (3 of 5 questions owed), per-chunk threshold filtering.
**Day 41 Outcome:** ✅ Re-ran the Day 31 eval against the live Gemini-backed app: 12/13 (92.3%). Found the eval had no refuse cases and would hit the Day 38 rate limit (5 req/60 s), so added a 15 s `finally: time.sleep` and 3 out-of-scope questions; all 3 refused correctly. The one failure (Q1 "what is temperature", keyword `logits`) is a too-narrow keyword, not an app bug. Built a threshold sweep (24 labelled questions, `projects/day-41-threshold-sweep/sweep.py`): 0.35 has the fewest total mistakes (0 false refusals, 2 false answers), so it stays. Real gap found: LoRA and GPT-4-context questions still get fake-sourced answers live, because distance measures topical similarity, not answerability, and the "answer only from context" prompt is ignored. Next (Day 42): a grounding / post-answer check.
**Day 42 Outcome:** ✅ Built a grounding check so out-of-scope questions that pass the distance threshold are refused instead of answered from model memory with fake sources. The model now returns JSON `answer` + `quote` (empty strings if the notes lack the answer); code (`parse_answer`, `quote_in_context`, now inside `assistant.py`) verifies the quote appears in the retrieved chunks and fails closed otherwise; only validated answers are cached. Local test of 7 questions: LoRA and GPT-4-context (the Day 41 false answers) now refused, temperature/RAG/same-model/vague caching questions still answered. Found a false refusal from markdown in the notes (`**Temperature:** ...`) and fixed it by normalizing to letters and digits. Learned: provenance, verify in code not in the prompt, fail closed, what the quote check does and does not prove, and that an import from another day's folder would have crashed the Render deploy. Next (Day 43): add LoRA/GPT-4 to the live eval as should-refuse, re-run it after deploying, retry-once on bad JSON.

## RAG Backlog (parked on 2026-10-30, come back to these)

RAG is built end to end (Days 10-42). These are the leftovers, in the order I'd do them, so nothing is lost when I move to a new topic.

**Close-out (about 20-30 min, do first):**
1. DONE 2026-10-30 (verified on prod): Confirm the Day 42 deploy on the live site: "what is temperature" answers; LoRA and "context window of GPT-4" say "No relevant notes found".
2. DONE 2026-10-30 (live eval 14/15; ids 14, 15 pass): Add LoRA and GPT-4-context to `projects/day-31-deployed-evals/eval_questions.json` as should-refuse (ids 14, 15, keyword `no relevant notes`); re-run the live eval for a before/after number.
3. DONE 2026-10-30 (`logits` -> `random`, answer was correct, not re-run yet): Widen Q1's expected keyword (`logits`): verify the answer is correct first, add alternatives deliberately.
4. Retry the model call once when `parse_answer` returns `None` (the code currently refuses immediately).
5. Refusal paths in `answer_question` skip `_usage_info`, so the cost of a refused call is not recorded; decide whether to track it.

**Small improvements:**
6. Pass only chunks that are individually under the threshold (today the gate checks only the closest chunk, then all 10 go to the model).
7. Answer-vs-quote word-overlap (or embedding) check, for the "real but irrelevant quote" weakness.
8. `ingest.py`: staleness check or reminder when notes change, honour `retryDelay`, save incrementally, build the output path from `__file__`.
9. `cheatsheet.md` has no summary for Days 31-39.

**Bigger RAG topics from `roadmap-ai-engineer-fde.md` (Phase 1 and 2):**
- Retrieval-only metrics: recall@k and MRR (did the right chunk come back, separate from answer quality).
- Hybrid search (BM25 + vectors, reciprocal rank fusion), reranking, structure-aware chunking, contextual retrieval.
- LLM-as-judge grading (check judge vs my own labels), a golden set of 30+ questions including refuse cases.
- Tracing: prompt, chunks, answer, latency, tokens, cost per request.
- Evals in CI: run the eval on every push and fail on regression.
- Still open from the Section 6 list: privacy/PII handling, human review loops.

**Revision debt:** open rows in `evals/mistakes-log.md` (why-explanations: provenance, what the quote check proves, same-model rule, threshold tied to a model's scale). Keep about 40% of each session on these while learning new topics.

## Progress Summary

| Area | Status |
| --- | --- |
| LLM basics | ✅ Complete |
| Tokens | ✅ Complete |
| Context window | ✅ Complete (deep) |
| Temperature | ✅ Complete |
| Embeddings | ⚠️ Corrected (was mixing with token prediction) |
| Internal pipeline | ⚠️ Corrected (was missing transformer/attention stage) |
| RAG | ❌→✅ Corrected (was fundamentally wrong — see Day 3) |
| Search vs LLM | ⚠️ Corrected (retrieve vs generate) |
| LLMs good at | ✅ Complete (10 categories) |
| LLMs bad at | ✅ Complete |
| Notes written | ✅ Complete |
| Concepts in own words | ✅ Complete |
| Day 1 complete | ✅ |
| Day 2 complete | ✅ |
| Day 3 complete | ✅ (knowledge test + corrections) |
| First API call | ✅ (via AI Studio Playground) |
| Day 4 complete | ✅ |
| Inference lifecycle | ✅ Complete |
| LLM statelessness | ✅ Complete |
| System prompts | ✅ Complete |
| Prompt engineering | ✅ Complete (persona, format, instruction control) |
| API parameters | ✅ Complete (temperature, max_tokens, model, stream) |
| Local vs cloud inference | ✅ Complete |
| Ollama HTTP API | ✅ Complete (generate + chat endpoints, request format) |
| Model parameters (B) | ✅ Complete |
| Streaming | ✅ Complete |
| Output token control | ✅ Complete |
| Attention cost (n²) | ✅ Complete |
| Semantic search concept | ✅ Complete (the "aha moment" example) |
| Quantization | ✅ Noted (learn deeper later) |
| Free API alternatives | ✅ Complete |
| Consumer→builder mindset | ✅ Complete |
| AI engineer stack | ✅ Complete |
| Day 5 complete | ✅ (deep reading session) |
| Ollama installed + running | ✅ Complete |
| Local inference observed | ✅ Complete (token-by-token generation, speed) |
| Memory test (proved stateless) | ✅ Complete (model forgot "My fav language is Go") |
| Small model limitations | ✅ Complete (hallucination, weak code, verbose) |
| Prompt sensitivity (hands-on) | ✅ Complete (plain vs persona prompting) |
| Chat UI = HTTP API wrapper | ✅ Complete |
| Compound AI system formula | ✅ Complete (Model + Retrieval + Tools + Memory + UI) |
| Day 6 complete | ✅ (hands-on Ollama experiments) |
| Terminal chatbot | ✅ Complete (Day 08) |
| Tokenization hands-on (tiktoken) | ✅ Complete (Day 07) |
| Embeddings hands-on (all-minilm) | ✅ Complete (Day 07) |
| Pooling concept | ✅ Complete (Day 09) |
| Semantic search | ✅ Complete (Day 09) |
| RAG system | ✅ Complete (Day 10) |
| Chunking strategy | ✅ Complete (Day 11) |
| RAG over real files | ✅ Complete (Day 11) |
| Chunk filter (min length) | ✅ Complete (Day 11) |
| Retrieval miss diagnosis | ✅ Complete (Day 11) |
| Persistent embeddings | ✅ Complete (Day 12) |
| Source tracking | ✅ Complete (Day 12) |
| Retrieval debugging | ✅ Complete (Day 12) |
| Source deduplication | ✅ Complete (Day 12) |
| Score threshold (refuse low-confidence) | ✅ Complete (Day 12) |
| Corpus exclusion (SKIP_FILES) | ✅ Complete (Day 12) |
| Retrieval vs generation quality separation | ✅ Complete (Day 12) |
| Structured JSON output | ✅ Complete (Day 13) |
| Format compliance handling | ✅ Complete (Day 13) |
| Day 13 complete | ✅ (structured output) |
| ChromaDB vector database | ✅ Complete (Day 14) |
| HNSW index concept | ✅ Complete (Day 14) |
| Distances vs scores | ✅ Complete (Day 14) |
| Day 14 complete | ✅ (ChromaDB) |
| Cloud API integration (Groq) | ✅ Complete (Day 15) |
| API key management (.env, .gitignore) | ✅ Complete (Day 15) |
| OpenAI-compatible format | ✅ Complete (Day 15) |
| Day 15 complete | ✅ (cloud API, Groq + Llama) |
| Day 7 complete | ✅ (pipeline hands-on: tokenization + embeddings) |
| Day 8 complete | ✅ (terminal chatbot) |
| Day 9 complete | ✅ (semantic search) |
| Day 10 complete | ✅ (RAG system) |
| Day 11 complete | ✅ (RAG over real notes, chunking) |
| Day 12 complete | ✅ (RAG production improvements) |
| RAG evaluation system | ✅ Complete (Day 16) |
| Automated testing (20 questions) | ✅ Complete (Day 16) |
| Answer matching strategy | ✅ Complete (Day 16) |
| Source validation | ✅ Complete (Day 16) |
| Pass rate baseline (5%) | ✅ Complete (Day 16) |
| Day 16 complete | ✅ (RAG evals) |
| Git diff capture (subprocess) | ✅ Complete (Day 17) |
| Structured JSON output + Groq | ✅ Complete (Day 17) |
| Mode support (unstaged/staged/both) | ✅ Complete (Day 17) |
| CLI error handling + fallbacks | ✅ Complete (Day 17) |
| Day 17 complete | ✅ (git-ai-summary CLI) |
| Memory strategy boundaries | ✅ Complete (Day 18) |
| Tool-calling loop rules | ✅ Complete (Day 18) |
| Runnable mock loop prototype | ✅ Complete (Day 18) |
| One-shot/multi-turn mode toggle | ✅ Complete (Day 18) |
| Day 18 complete | ✅ (workflow topics foundation) |
| Real model planner integration | ✅ Complete (Day 19) |
| Real tool executor integration | ✅ Complete (Day 19) |
| Allowed-action guardrails | ✅ Complete (Day 19) |
| Day 19 complete | ✅ (planner + executor milestone) |
| check_git_status tool action | ✅ Complete (Day 20) |
| planner_source log metadata | ✅ Complete (Day 20) |
| retry_attempts log metadata | ✅ Complete (Day 20) |
| Day 20 complete | ✅ (observability + extended tools) |
| Step logs persisted to timestamped JSON | ✅ Complete (Day 21) |
| Day 21 complete | ✅ (run log persistence) |
| Conversation history in planner context | ✅ Complete (Day 22) |
| Day 22 complete | ✅ (planner memory across steps) |

## Day 1 - LLM Basics

**Date:** April 30 – May 5, 2026

### Goal

Build a beginner-level mental model of LLMs so future API work makes sense.

By the end of today, you should be able to explain these in your own words:

- What an LLM is
- What tokens are
- What a context window is
- What temperature means
- What embeddings are at a high level
- What LLMs are good at
- What LLMs are bad at

### Time Budget

Target: 60-90 minutes

Suggested split:

- 45-60 minutes: watch/read one intro resource
- 20 minutes: write notes
- 10 minutes: explain concepts in your own words

### Resources

Pick one primary resource today. Do not jump between too many tabs.

Recommended options:

- Andrej Karpathy: Intro to Large Language Models
- Google Machine Learning Crash Course: Intro to Large Language Models
- Anthropic docs: Prompt engineering overview
- OpenAI docs: Text generation overview

### Checklist

- [x] Watch or read one beginner LLM introduction.
- [x] Write 10 bullet-point notes.
- [x] Explain tokens in your own words.
- [x] Explain context window in your own words.
- [x] Explain temperature in your own words.
- [x] Explain embeddings in your own words.
- [x] Write examples of tasks LLMs are good at.
- [x] Write examples of tasks LLMs are weak or risky at.
- [x] Write one question you still have.
- [x] Mark Day 1 complete.
- [x] Mark Day 2 complete.

### Notes

- An LLM is a giant neural network trained on text data to predict the next token — repeat that billions of times and you get something that looks like reasoning.
- The "T" in GPT stands for Transformer. The Attention mechanism inside Transformers lets the model decide which earlier words matter most when generating the next one.
- Training pipeline: raw text → tokenize → convert to vectors → train neural network → adjust billions of parameters → model that predicts text well.
- LLMs are called "large" because of massive training data, massive model size, and massive compute (thousands of GPUs).
- A token is usually a word, part of a word, punctuation, or code symbol. `unbelievable` → `["un", "believ", "able"]`.
- Rough rule: 1 token ≈ 0.75 English words. Code tends to use more tokens because symbols get split aggressively.
- LLM pricing is token-based: input tokens + output tokens = cost. A badly optimised prompt is a money leak.
- Context window = the whiteboard the model writes on. Everything — system prompt, chat history, your input, its output — must fit. Old content drops when full.
- Context window sizes: 8k (older), 32k, 128k, 1M+ tokens. Bigger = more expensive + slower but can handle entire codebases or books.
- Even inside the context window, recent tokens get more attention than old ones. Stuffing irrelevant text creates "information soup" and degrades quality.
- Temperature controls how the model samples the next token from its probability distribution. Low = picks safest option. High = spreads probability more evenly, allows surprising picks.
- Temperature does NOT add knowledge — same model, different caffeine level. Use low (0.1-0.3) for code/structured output, high (0.9-1.2) for creative writing.
- Embeddings are vectors (lists of floats) that encode meaning. Similar meaning → similar vectors → close in vector space. `king - man + woman ≈ queen` actually works in vector math.
- Embeddings power semantic search, RAG, recommendations, and clustering. They are the "understanding layer" between raw text and LLMs.
- The strongest AI systems are: LLM + tools + memory + retrieval + execution — not LLM alone.
- LLMs are probabilistic, not deterministic. They pick from a probability distribution each token — that is why the same prompt can give different outputs.

### Concepts In My Own Words

#### What is an LLM?

A Large Language Model is a neural network trained on enormous amounts of text. Its one core job is to predict the next token given all previous tokens. Do that billions of times across books, code, and conversations, and the model ends up compressing human language patterns into math. It looks like reasoning because good enough prediction eventually simulates reasoning. It is not "thinking" — it is an absurdly advanced autocomplete trained on humanity's text.

#### What are tokens?

A token is the basic unit an LLM processes. Not exactly a word — more like a word-piece. The tokenizer splits text into chunks the model can work with as numbers. `"ChatGPT is cool"` might become `["Chat", "G", "PT", " is", " cool"]`. This matters because pricing, speed, and the context window are all measured in tokens, not words. 1 token ≈ 0.75 English words.

#### What is a context window?

The context window is the AI's short-term working memory — a whiteboard of fixed size. Everything on it counts: system instructions, previous messages, your current prompt, and the model's reply. Once you hit the limit, old content gets erased and the model has no access to it. This is not emotional forgetting — the text literally no longer exists in its active memory.

Sizes vary: 8k (older models), 32k, 128k, even 1M+ tokens. Bigger context = more capability but also more cost and latency. Important subtlety: even within the window, recent and relevant tokens get more attention than old distant ones. Blindly stuffing 500 pages in creates "information soup" — this is why RAG was invented. Instead of dumping everything in, RAG retrieves only the relevant chunks and sends just those to the model.

#### What is temperature?

Temperature controls how the model picks the next token from its probability distribution. Every token prediction produces a ranked list like: coffee 50%, tea 30%, lava 0.01%. Temperature reshapes that list before sampling.

- **Low temperature (0.0–0.3):** Concentrates probability on the top choices. Output is stable, predictable, and focused. Use for code, SQL, structured JSON, APIs.
- **High temperature (0.9–1.5):** Flattens the distribution. Less obvious tokens become viable. Output is creative, varied, sometimes surprising. Use for brainstorming, storytelling, creative writing.
- Temperature does NOT change what the model knows — it only changes how adventurous the token selection becomes. Same brain, different caffeine level.
- Even at temperature 0, outputs may not be perfectly deterministic due to hardware parallelism and backend optimisations.

Practical guide: coding assistant → 0.1–0.3, customer support → 0.3–0.5, general chatbot → 0.7, creative writing → 0.9–1.2.

#### What are embeddings?

Embeddings are numerical vector representations that encode the meaning of text (or code, images, users, products) as a list of floats — usually 384, 768, or 1536 dimensions. The key property: similar meaning → similar vectors → close together in vector space. This is not keyword matching; it is meaning matching.

Famous example: `king - man + woman ≈ queen`. The vectors actually encode semantic relationships that arithmetic can manipulate.

How they power RAG:
1. Split documents into chunks.
2. Generate an embedding for each chunk (one API call per chunk).
3. Store in a vector database.
4. At query time, embed the user's question.
5. Find the nearest chunk embeddings by cosine similarity.
6. Send only those relevant chunks to the LLM as context.

Result: private company chatbot without retraining the model. Embeddings are the "understanding layer" of modern AI systems.

Distinction to keep clear: tokens = break text into processable pieces; embeddings = represent meaning numerically; LLM = predict next tokens.


### LLMs Are Good At

- **Language and conversation:** explaining, summarising, translating, rewriting, tutoring, brainstorming
- **Coding:** boilerplate, debugging, explaining code, refactoring, test generation, SQL, regex, learning new frameworks fast
- **Pattern recognition:** spotting structure, relationships, and intent from examples without explicit rules
- **Summarisation:** compressing PDFs, meetings, logs, research papers into bullet points without emotional damage
- **Text transformation:** formal → casual, notes → blog, code → explanation, paragraph → bullets — any format/style shift
- **Knowledge retrieval (with caveats):** history, science, programming, business — but not guaranteed accurate, not a database
- **Reasoning-style tasks:** step-by-step problem decomposition, logic patterns, interview-style questions (especially with "think step by step")
- **Generating synthetic data:** mock APIs, fake datasets, test cases, placeholder content
- **Semantic understanding:** meaning-based search and recommendations via embeddings + transformers
- **Learning acceleration:** dramatically reduces friction from "I want to build X" to "I shipped X" for solo devs and learners

### LLMs Are Weak Or Risky At

- **Hallucination:** stating wrong facts with complete confidence — the dangerous 5% genius/nonsense ratio
- **Exact arithmetic:** a tiny calculator beats an LLM on `187463 × 92827` every time
- **Guaranteed factual accuracy:** they are pattern predictors, not databases — combine with search/retrieval for truth-critical tasks
- **Long-term memory:** no persistent memory across sessions without explicit memory systems
- **True understanding:** simulating reasoning ≠ understanding; fails hilariously on simple logic it hasn't seen in training
- **Real-world grounding:** only knows the world through text and images, not direct experience
- **Reliability under ambiguity:** vague prompts produce wildly inconsistent results

The fix: LLM + tools + databases + search + calculators + memory systems = the strong production pattern.

### Questions I Still Have

- ✅ How does temperature control randomness? → Answered: it reshapes the probability distribution before sampling — low temp concentrates mass on top tokens, high temp flattens it.
- How exactly are embeddings stored and queried in a vector DB? (cosine similarity search mechanics)
- What happens internally when the context window is exceeded — does the model truncate from the start, middle, or use a sliding window?

### Day 1 Reflection

**What felt clear?**

The token → number → neural network → prediction pipeline. The attention mechanism analogy ("which earlier word matters most right now") was very clear.

**What felt confusing?**

Temperature not yet covered at the time. Embeddings conceptually clear but storage in vector DB still fuzzy.

**What should I review tomorrow?**

- Temperature and how it affects output variability ✅ done in Day 2
- How embeddings are generated via API ✅ done in Day 2
- Context window limits for main models (GPT-4, Claude, Llama) — still to verify exact numbers

**Day 1 Status:** ✅ Complete

## Day 2 - Temperature, Deeper Context Window, Deeper Embeddings, LLMs Strengths and Weaknesses

**Date:** May 5, 2026

### What Was Learned

- Temperature: full understanding of probability distribution shaping, practical ranges, and when to use what value.
- Context window (deep): the whiteboard mental model, RAG as the solution to stuffing, attention degradation for distant tokens, real model size comparisons.
- Embeddings (deep): vector dimensions, cosine similarity, the famous `king - man + woman ≈ queen` relationship, the full RAG pipeline from chunk → embed → store → retrieve → generate.
- LLMs good at: expanded to 10 clear categories with examples.
- LLMs bad at: expanded with the production fix pattern (LLM + tools + memory + retrieval).

### Day 2 Checklist

- [x] Understand temperature fully.
- [x] Deepen context window understanding.
- [x] Deepen embeddings understanding.
- [x] Map out 10 LLM strength categories.
- [x] Map out LLM weakness categories with fixes.

### Day 2 Reflection

**What felt clear?**

Temperature clicked immediately once framed as "probability distribution shaping not knowledge changing." The RAG pipeline as the answer to context window limitations was a strong insight.

**What is still fuzzy?**

- Exact mechanics of cosine similarity search in a vector DB.
- What happens internally when context is exceeded (truncation strategy).

**Day 2 Status:** ✅ Complete

## Day 3 - Knowledge Test and Corrections

**Date:** May 5, 2026

### What Happened

Instead of jumping to API calls, I took a 16-question knowledge test covering everything from Day 1 and Day 2. The test exposed real gaps — things I thought I understood but was actually mixing up or had fundamentally wrong.

### Test Score Breakdown

| Area | Score | Notes |
| --- | --- | --- |
| Tokens | ✅ Strong | Solid on what they are, why they matter, code tokenization |
| Context window | ✅ Strong | Clear on limits, overflow, attention degradation |
| Temperature | ✅ Strong | Probability distribution shaping, practical ranges |
| Internal pipeline | ⚠️ Partial | Was mixing embedding stage with prediction stage |
| Embeddings | ⚠️ Partial | Kept confusing embeddings with token prediction |
| RAG | ❌ Wrong | Thought it was about privacy — it is about retrieval efficiency |
| Search vs LLM | ⚠️ Weak | Did not separate retrieval from generation |
| Why LLMs seem intelligent | ⚠️ Shallow | Said "lots of data" — missed pattern learning and emergence |

**Overall:** ~55-60%. Good on basics, major gaps on embeddings role, RAG, and search vs generation.

### Gaps Identified and Corrected

1. **Internal LLM pipeline** — clear separation: tokens → embeddings → transformer + attention → probability distribution → sampling
2. **Embeddings are representation, not prediction** — they convert tokens to meaning vectors, the transformer does the actual processing
3. **Two uses of embeddings** — inside LLM (internal layer) vs for RAG/search (embedding model API)
4. **RAG corrected** — NOT about privacy. It is about retrieval efficiency: retraining is expensive, RAG retrieves relevant chunks dynamically
5. **RAG pipeline** — docs → chunk → embed → vector DB → query embed → similarity search → retrieve → send to LLM → answer
6. **Search vs LLM** — search RETRIEVES existing info, LLM GENERATES new text. Modern AI combines both
7. **Why LLMs seem intelligent** — language contains reasoning patterns, prediction at scale learns structure, transformers learn relationships, emergence at scale
8. **Code tokenization** — code uses more tokens because symbols, brackets, operators all get split into individual tokens
9. **Cosine similarity** — measures angle between vectors for meaning comparison, powers vector database search

### Day 3 Reflection

**What the test proved I know well:**
Token mechanics, context window behavior, temperature control. These are solid.

**What the test exposed:**
I was treating the LLM pipeline as a blur — "text goes in, answer comes out." The test forced me to separate the stages and understand what each one does.

The RAG gap was the biggest. I had a completely wrong mental model (privacy/local hosting) when it is actually about retrieval efficiency and avoiding expensive retraining.

**Lesson learned:**
Testing yourself before moving on catches gaps that self-study hides. I thought I was ready for API calls, but I needed these corrections first.

**Day 3 Status:** ✅ Complete

## Day 4 - First LLM Interaction via Playground

**Date:** May 6, 2026

### What Happened

Instead of setting up local code and API keys, I used Google's AI Studio web playground to interact with the Gemini model directly. This was a great way to achieve the day's goal (make a first API call) without any friction.

### The Experiment

- **Tool:** Google AI Studio
- **Model:** Gemini
- **Prompt:** "explain goroutine simply"
- **Experiment:** Run the same prompt multiple times with different temperature settings to observe the variability in the model's responses.

### Key Learnings

1.  **LLMs are not deterministic:** The same prompt produced three different, high-quality answers. This is a core feature. The model explores different probable paths in its predictions.
2.  **Temperature drives variability:** The differences in the responses (new analogies like "Chef" vs. "Office Interns", different phrasing) are a direct result of temperature.
3.  **Playgrounds are powerful learning tools:** You can learn a huge amount about LLM behavior (prompting, system instructions, parameters) without writing a single line of code.
4.  **Models are excellent explainers:** The AI provided simple, accurate explanations of a complex programming concept, complete with analogies and code examples. This is a primary strength.
5.  **Grounding provides sources:** The `[1][2][3]` annotations in the responses show the model using "grounding" — checking its generated text against Google Search to provide sources and improve factuality.

### Day 4 Reflection

This was a smart shortcut. The goal was to understand the input/output behavior of a real model, and the playground was the fastest way to do that. I now have a concrete feel for how temperature affects output and how a model can be a powerful explanatory tool.

**Day 4 Status:** ✅ Complete

## Day 5 - Inference, Local Models, API Lifecycle, AI Engineer Stack

**Date:** May 7–12, 2026

### What Happened

Deep reading session over several days. Tried to get the Gemini API working via code but hit issues. Shifted to studying the full picture of how AI applications actually work — inference pipelines, local vs cloud models, the API lifecycle, what parameters control, and what the practical AI engineering stack looks like.

### Key Concepts Learned

1. **Inference** — using a trained model to generate output. Not training. Every API call = inference.
2. **LLMs are stateless** — no memory between requests. Chat apps re-send the entire conversation history every time. "Memory" is an app-level feature, not a model feature.
3. **System prompts** — behavior-shaping instructions sent before the user's message. They define personality, output format, and constraints.
4. **API parameters** — temperature, max_tokens, model selection, streaming. Each one is a control lever.
5. **Local inference (Ollama)** — run models on your own machine. Free, private, but limited by hardware. Good for learning.
6. **Model parameters** — what "7B" means. More parameters = smarter but slower and heavier. Phi-3 Mini (3.8B) is enough for learning.
7. **AI engineer vs ML researcher** — build products with AI (engineer) vs build new models (researcher). The engineer path is the high-leverage move.
8. **The build path** — chatbot → semantic search → mini RAG → knowledge assistant. Each phase makes the next one obvious.
9. **What NOT to learn yet** — LangChain, agents, fine-tuning, multi-agent systems. Build the fundamentals first.

### Day 5 Reflection

This was a theory-heavy period but important. The biggest insight: LLMs being stateless changes everything about how AI apps are designed. Chat history management, context window budgeting, and token cost control are all engineering problems that the app developer handles — the model just predicts tokens.

Ready to move from reading to building. Next: actually write code that calls an LLM.

**Day 5 Status:** ✅ Complete

## Day 6 - Hands-On Ollama Experiments

**Date:** May 12, 2026

### What Happened

Installed Ollama, pulled `phi3:mini`, and ran real experiments locally. Watched token-by-token generation, tested memory (failed), tested code generation (hallucinated), and observed prompt sensitivity firsthand. Also attempted the Gemini API via code — didn't work, but the local experiments delivered massive learning.

### Key Concepts Learned (Hands-On)

1. **Local inference is visible** — watched tokens generate one by one on CPU. Now inference speed, token costs, and context window limits are tangible, not theoretical.
2. **Memory proved fake** — told model "My favorite language is Go", asked later, it forgot. Proves: memory is an app-level feature, not a model feature. Apps re-send full history every time.
3. **Small model hallucination** — BFS code had wrong symbols (#), verbose output, bloated logic. Fewer parameters = fewer patterns = more guessing.
4. **Prompt sensitivity observed** — "Explain Redis" vs "Explain Redis like a senior backend engineer" gave completely different outputs from the same model. The prompt IS the interface.
5. **Chat UI demystified** — the terminal chat is just HTTP POST to localhost:11434/api/generate → JSON response. Any code can replace it.
6. **Compound AI system formula** — Model + Retrieval + Tools + Memory + UI = modern AI product. Raw LLM alone is not a product.
7. **Cloud vs local speed** — cloud feels instant because of GPU clusters, batching, parallel hardware. Local CPU processes tokens sequentially.
8. **Phase 2 entered** — shifted from "I know the words" to "I understand the system" through hands-on experimentation.

### Day 6 Reflection

This was the most important day so far. Everything from Days 01-05 was theoretical. Today, concepts became real:
- I SAW tokens being generated one at a time
- I PROVED the model has no memory
- I OBSERVED hallucination in code
- I FELT the difference between a generic prompt and a good prompt

The model is just an HTTP API server. The "intelligence" is in the weights. The "product" is the engineering around it.

**Day 6 Status:** ✅ Complete
