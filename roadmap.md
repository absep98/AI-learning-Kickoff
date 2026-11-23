# AI Learning Roadmap for a Software Engineer

Created: April 30, 2026

## Why This Plan Exists

You are a software engineer and you are worried that AI will reduce traditional software jobs over the next 1-2 years. The best response is not to pause everything and become a machine learning researcher. The best response is to become an AI-native software engineer: someone who can use AI tools daily, build AI-powered features, evaluate quality, control cost and risk, and ship useful products.

Your goal is to stay relevant by combining strong software engineering with practical AI application engineering.

## Target Role

Aim for this profile:

**AI-native Software Engineer / AI Product Engineer**

This means you can:

- Build normal production software: frontend, backend, APIs, auth, databases, jobs, payments, deployment.
- Use AI coding tools to move faster without losing engineering judgment.
- Integrate LLM APIs into real products.
- Build RAG systems over private data.
- Build tool-using workflows and controlled agents.
- Evaluate AI output with tests, traces, and user feedback.
- Handle cost, latency, hallucinations, privacy, and prompt injection.
- Explain trade-offs clearly in interviews or product discussions.

## Guiding Principle

Learn AI by building useful things, not by collecting courses.

Use this loop:

1. Learn one concept.
2. Build a tiny feature with it.
3. Test it.
4. Write down what worked and failed.
5. Improve it.
6. Ship or publish the result.

## What To Learn In Order

### 1. AI-Assisted Development

Purpose: use AI to become faster at your existing software work.

Learn:

- How to ask AI for implementation options.
- How to use AI for debugging.
- How to ask AI to review your diff.
- How to generate focused tests.
- How to verify AI-generated code instead of blindly trusting it.

Daily practice:

- Use Copilot, Cursor, Claude, ChatGPT, or similar tools while coding.
- Ask AI to explain unfamiliar code.
- Ask AI for edge cases before you implement.
- Ask AI to create test cases after you implement.
- Ask AI to review your code before you open a PR.

Success signal:

- You can complete routine tasks faster while still understanding every line that ships.

### 2. LLM Application Basics

Purpose: understand how LLM APIs behave in real applications.

Learn:

- Tokens
- Context windows
- Temperature
- Model selection
- Structured JSON output
- Streaming responses
- Rate limits
- Retries
- API errors
- Cost tracking
- Prompt versioning
- Secrets management

Build:

- A small CLI tool that calls an LLM API and returns structured output.

Success signal:

- You can build a simple AI feature without a framework.

### 3. Prompt Engineering With Evals

Purpose: stop treating prompts as magic text and start treating them as product logic.

Learn:

- System/developer instructions
- User inputs
- Few-shot examples
- Output schemas
- Prompt chaining
- Prompt regression tests
- Success criteria
- Failure cases

Build:

- A prompt test file with 10-20 real examples.
- A script that runs the prompt against those examples.
- A simple pass/fail review process.

Success signal:

- You can improve a prompt without relying only on vibes.

### 4. RAG: Retrieval-Augmented Generation

Purpose: build AI features that answer questions using private or product-specific data.

Learn:

- Embeddings
- Chunking
- Vector search
- Hybrid search
- Reranking
- Source citations
- Document parsing
- Retrieval evaluation
- Hallucination control

Build:

- ✅ Toy RAG with hardcoded documents (Day 10)
- **RAG over real files** — read `days/*.md`, chunk by paragraph, embed chunks, search your own notes (Day 11)
- Chat with project docs.
- Chat with PDFs.
- Internal knowledge-base assistant.

Success signal:

- Your system can answer questions using supplied documents and cite where the answer came from.

### 5. Tool Calling And Workflows

Purpose: let the model use functions/APIs safely.

Learn:

- Function/tool schemas
- Tool results
- Multi-step workflows
- Human approval
- Permission boundaries
- Tool-call logging
- Max step limits
- Recovery from failed tool calls

Build:

- GitHub issue assistant.
- Support-ticket assistant.
- Personal work assistant.
- Code review helper.

Success signal:

- The AI can take useful actions through your code while staying observable and controlled.

### 6. AI Product Engineering

Purpose: make AI features production-ready.

Learn:

- Logging and tracing
- Prompt/model evals
- Human review loops
- Cost monitoring
- Latency optimization
- Caching
- Privacy and PII handling
- Prompt injection defense
- User feedback loops
- Model fallback strategy

Success signal:

- You can explain not only how the AI feature works, but how you know it works.

## Six-Month Roadmap

## Post Day 16 Continuation Options

These are the next tracks after completing Day 16 (RAG evals):

### Option A: Improve RAG To 80%+

Goal: increase eval pass rate from current baseline by improving retrieval and answer faithfulness.

Tasks:

- Improve retrieval ranking (semantic + keyword overlap).
- Tune prompt for exact values/model names from context.
- Add retrieval debug output for failed eval questions.
- Re-run eval after each change and track score movement.

Success signal:

- Eval pass rate reaches 80% or higher on the 20-question set.

### Option B: Build git-ai-summary CLI ✅ COMPLETE (Day 17)

Goal: apply structured-output + cloud API skills to a practical developer tool.

Tasks:

- ✅ Read git diff/commit text (unstaged/staged/both modes)
- ✅ Generate summary, risk list, and commit message suggestions
- ✅ Output strict JSON and handle API errors with fallbacks
- ✅ CLI mode support with `python git_ai_summary.py [mode]`
- ✅ Groq integration with llama-3.1-8b-instant
- ✅ Robust JSON parsing with markdown fence handling

Success signal:

- ✅ Tool reliably summarizes real diffs with actionable risks/tests
- ✅ End-to-end tested across all modes
- ✅ Error handling and graceful degradation working

### Option C: Start Month 2 Workflow Topics

Goal: move from single-call apps to AI coding workflows.

Tasks:

- Add conversation memory strategies.
- Introduce tool-calling loop patterns.
- Add safety limits and observability for multi-step runs.

Success signal:

- You can build a controlled multi-step assistant workflow.

### Active Next Step

- Current choice: **Option C (Start Month 2 Workflow Topics)** — complete.
- Day 20 status: check_git_status tool added, planner_source and retry_attempts metadata in step logs.
- Day 21 status: step logs persisted to a timestamped JSON file (`run_logs/`) after each run.
- Day 22 status: conversation history added to planner context — the model now sees prior steps in the same run.
- Option C success signal met: a controlled multi-step assistant workflow is built and working.
- Day 23 status: loop hardened — natural-language final response built from `completed_actions`, retries that fail after all attempts surface in that response, and the loop stops early after 2 consecutive `ask_clarification` results instead of running all 8 steps.
- Next task: move to Month 2's main task list — using AI daily in a coding workflow and shipping one actual AI feature in a real app.
- Day 24 status: built `repo_assistant.py`, combining Day 14's RAG retrieval with tool routing (`check_git_status`) via a rule-based planner — the first real "ship a feature" step under Month 2's main task.
- Day 25 status: upgraded the planner to a model-based one (Groq, with rule-based fallback) — routes ambiguous phrasing correctly, not just literal keywords.
- Day 26 status: added `read_progress_files` as a third tool, so progress/day questions are answered from real data instead of RAG guessing.
- Decision: `repo_assistant.py` is feature-complete as a CLI prototype. Next step is wrapping it in a FastAPI web API + simple frontend and deploying it, so it's a live, demoable feature rather than a local script only — this is the portfolio-facing version of "ship an actual AI feature in a real app."
- Day 27 status: built `projects/day-27/awesome-project/` — a FastAPI app (`main.py` + `assistant.py`) wrapping all 3 `repo_assistant.py` actions behind a `POST /ask` endpoint, verified working via live HTTP requests. `REPO_ROOT` and the ChromaDB path are now env-var-configurable for deployment.
- Remaining before real deployment: the embedding call depends on local Ollama (`localhost:11434`), which won't exist on a deployed server — this needs a cloud-reachable embedding solution (or switching embeddings to Groq/another hosted API) before deploying.
- Day 28 status: solved the Ollama blocker — replaced the embedding HTTP call with `sentence-transformers` running `all-MiniLM-L6-v2` directly in-process (no server dependency). Verified retrieval quality unchanged despite documents being embedded via Ollama and queries now embedded via `sentence-transformers`.
- Day 29 status: **deployed live** to Render at https://repo-assistant-api.onrender.com. Fixed three real deploy blockers: missing `requirements.txt` in git, ChromaDB collection not existing on a fresh server (self-healing rebuild from `days/*.md`), and an out-of-memory crash from `sentence-transformers`/`torch` on the 512MB free tier (fixed by switching to Hugging Face's hosted Inference API for embeddings). All 3 actions verified working via real public HTTP requests.
- Option C / Month 2 success signal met: an actual AI feature is shipped in a live, deployed, demoable app — not just a local script.
- Day 30 status: added a real frontend at `/chat` (live: https://repo-assistant-api.onrender.com/chat) so the deployment is a clickable product, not just a JSON API. Also discovered and fixed a stale local RAG collection (missing Days 17-29) — local and deployed RAG now both cover all 27 note files / 697 chunks.
- Day 31 status: built an eval harness (`projects/day-31-deployed-evals/`) testing the live `/ask` endpoint — 10 questions (7 RAG, 3 routing), 90% pass rate on first run, one genuine retrieval bug found.
- Day 32 status: diagnosed the Day 31 failure — paragraph-based chunking split a correct explanation across two chunks that individually lacked enough shared vocabulary with the question to rank well. Increased `n_results` from 5 to 10 and documented the chunking limitation. Confirmed live: the fix works, net pass rate held at 90% (a different, non-critical false-negative emerged from eval strictness, not an actual regression).
- Month 2's feature-shipping arc (Days 24-32) is complete: shipped, deployed, given a real UI, and hardened with actual evals rather than manual spot-checks.
- Day 33 status: tested the live deployment for prompt injection — 5/6 attempts correctly refused; 1 indirect extraction attempt got the model to paraphrase an unrelated retrieved snippet. Fixed via two-iteration system prompt hardening: forbidding verbatim quoting alone wasn't enough (model paraphrased the same disclosure instead), so added an explicit refusal rule for meta-questions about the assistant's own setup — confirmed live, normal functionality unaffected.
- Day 34 status: measured real latency on the live `/ask` endpoint before assuming what to optimize — found the actual bottleneck was a 43-second Render free-tier cold start, not RAG-vs-tool speed. Fixed for free with an external keep-alive ping (cron-job.org, every 10 minutes) plus a UX warning; confirmed with before/after measurements.
- Day 35 status: found and fixed a real model-fallback bug — `if not groq_client:` in `assistant.py` was dead code (Groq's client object is always truthy regardless of API key validity), while the actual safety net (`try/except` around the real API call) already worked. Matched `mock_loop.py`'s proven client-setup pattern so a missing key is now genuinely detected too, not just an invalid one.
- Day 36 status: added token/cost tracking to `/ask` (Section 6's "Cost monitoring" item) — and while testing it, discovered Groq had decommissioned the routing model (`llama-3.1-8b-instant`), silently masked by the very fallback verified on Day 35. Fixed by switching routing to `openai/gpt-oss-20b`; confirmed both rule-matchable and ambiguous-phrasing routing still work, live.
- Day 37 status: added a TTL-based cache (Section 6's "Caching" item), motivated directly by Day 36's cost data. Found and fixed a real cache-poisoning bug — a caller mutating a dict handed out by reference corrupted the cache itself, crashing every hit after the first. Fixed by copying at the cache boundary; confirmed live.
- Day 38 status: closed Month 4's "input length limit" and "rate limit handling" checklist items. Found the rate limiter silently never worked live — Render's reverse proxy meant `request.client.host` wasn't the real client IP — fixed via `X-Forwarded-For`. Also hit and fixed a real, unrelated production outage: Hugging Face's free Inference API credits ran out, crashing the whole app at startup since every deploy rebuilds the RAG collection from scratch; fixed with a `try/except` so a failed rebuild degrades gracefully instead of taking down the service.
- Day 39 status: added a thumbs up/down feedback loop (Section 6's "User feedback loops" item) — per-answer UUID, structured JSON-line logging, wired into `/chat`. Confirmed working end-to-end for tool-routed questions, locally and live. Found the Day 38 HF outage also blocks per-query embeddings (not just startup) — RAG questions still down; deliberately left as a separate follow-up task rather than scope-creeping into this day.
- Day 40 status (deployed): switched embeddings to Gemini (`gemini-embedding-001`, 768 dims). Free tier is 100 texts/min, so vectors are precomputed offline (`ingest.py` -> `embeddings.json`) and loaded at startup. Re-tuned `DISTANCE_THRESHOLD` from 0.75 to 0.35 after measuring in-scope vs out-of-scope distances. Live on Render and verified. Day 31 eval re-run still pending.
- Day 41 status: re-ran the Day 31 eval against the live app (12/13), found it had no refuse cases and would hit the rate limiter, fixed both, and measured the threshold on 24 labelled questions (0.35 best). Found distance measures topic, not answerability.
- Day 42 status: added a grounding check (JSON answer + quote, quote verified in code, fail closed). LoRA and GPT-4-context false answers are now refused locally. Deployed on push.
- Day 43 status: live-eval close-out done (14/15, Q1 keyword fixed); first native tool-calling round trip working in a scratch script (`projects/day-43-tool-calling/try_tools.py`), not yet in the live assistant. Revision block deferred.
- Day 44 status: tool calls arrive one at a time (needs a capped loop); a small model produced a malformed tool name, fixed by switching to `qwen/qwen3.8-27b`; loop not built yet. Revision block partly done (Q3 owed).
- Day 45 status: tool-calling loop with `run_tool` validation working in a scratch script; missing tool results made the model invent a note and a date. Not yet in the live assistant.
- Day 46 status: first MCP server built and tested (Inspector + Claude Code connected).
- Next task: finish native tool calling (loop over several calls, validate name and arguments in code, replace `model_plan_action`), then MCP (a known gap: the planner returns a bare action string). RAG leftovers are parked in the "RAG Backlog" section of `progress.md` (live-eval cleanup, retry once, per-chunk threshold, recall@k, hybrid search, reranking, LLM-as-judge, tracing, evals in CI) and get picked up between new topics.

## Month 1: Foundation And First AI Tool

Theme: learn by building your first small AI utility.

### Week 1

Tasks:

- [ ] Watch one beginner LLM intro.
- [ ] Learn tokens, context windows, temperature, embeddings at a high level.
- [ ] Read one LLM API quickstart: OpenAI or Anthropic.
- [ ] Make one basic API call from Node.js or Python.
- [ ] Make the model return structured JSON.

Recommended resources:

- Andrej Karpathy: Intro to Large Language Models
- Google Machine Learning Crash Course: Intro to LLMs
- OpenAI text generation docs
- Anthropic prompt engineering overview

### Week 2

Build project 1:

**git-ai-summary**

A CLI that summarizes git diffs or commits.

Features:

- [ ] Read a git diff or pasted diff.
- [ ] Generate summary.
- [ ] Generate risk list.
- [ ] Generate test suggestions.
- [ ] Return JSON output.
- [ ] Support streaming output.
- [ ] Handle API errors.
- [ ] Log estimated cost.

Example output:

```json
{
  "summary": "Adds payment webhook handling and subscription state updates.",
  "risks": ["Webhook replay handling may be missing"],
  "tests": ["Test duplicate webhook events", "Test failed payment transition"]
}
```

### Week 3

Improve the tool:

- [ ] Add 10 sample diffs.
- [ ] Write expected output qualities.
- [ ] Compare outputs manually.
- [ ] Improve the prompt.
- [ ] Track failures in a markdown table.

### Week 4

Package the learning:

- [ ] Write a README.
- [ ] Write a short case study.
- [ ] Record what worked and what failed.
- [ ] Add this project to your portfolio or private notes.

Month 1 outcome:

- You can call an LLM API directly.
- You understand structured outputs, retries, streaming, and cost basics.
- You have one useful AI developer tool.

## Month 2: AI Coding Workflow And A Product Feature

Theme: use AI in daily software engineering and add one practical AI feature.

Tasks:

- [ ] Use AI in your coding workflow every workday.
- [ ] Ask AI for implementation options before coding.
- [ ] Ask AI for test cases after coding.
- [ ] Ask AI to review your diff.
- [ ] Track where AI helped and where it failed.

Build project 2:

Add a simple AI feature to an app, extension, or small product.

Good feature ideas:

- AI summary
- AI categorization
- AI template generator
- AI bug explanation
- AI writing assistant
- AI support reply draft
- AI code comment explainer

Minimum requirements:

- [ ] One clear user problem.
- [ ] One LLM API call.
- [ ] Loading state.
- [ ] Error state.
- [ ] Retry behavior.
- [ ] Cost-safe prompt length limits.
- [ ] Basic tests.

Month 2 outcome:

- You are faster with AI-assisted development.
- You have shipped or built one actual AI product feature.

## Month 3: RAG Project

Theme: build AI over your own data.

Build project 3:

**Chat with project docs** or **Chat with PDFs**

Suggested stack:

- Frontend: React or Next.js
- Backend: Node.js/Express, Next.js API routes, or Python/FastAPI
- Vector store: Supabase pgvector, Chroma, Qdrant, or Postgres + pgvector
- LLM: OpenAI or Anthropic

Features:

- [ ] Upload or index documents.
- [ ] Split documents into chunks.
- [ ] Generate embeddings.
- [ ] Store embeddings.
- [ ] Retrieve relevant chunks for a question.
- [ ] Ask the LLM to answer using only retrieved context.
- [ ] Show source citations.
- [ ] Show when answer is unknown.
- [ ] Log retrieved chunks for debugging.

Important concepts:

- Bad answers often come from bad retrieval, not bad generation.
- Chunking strategy matters.
- Citations increase trust.
- The model should say "I do not know" when context is insufficient.

Month 3 outcome:

- You understand the most common enterprise AI pattern: AI over private data.

## Month 4: Evals And Production Quality

Theme: move beyond demos.

Add evals to your RAG project.

Tasks:

- [ ] Create 20 real questions.
- [ ] Define expected answers or expected source documents.
- [ ] Write an eval script.
- [ ] Track pass/fail manually at first.
- [ ] Categorize failures.
- [ ] Add traces for prompt, retrieved chunks, answer, latency, and cost.

Failure categories:

- Bad retrieval
- Missing source data
- Prompt issue
- Hallucination
- Formatting issue
- Tool/API failure
- User asked unsupported question

Add production concerns:

- [ ] API key safety.
- [ ] Rate limit handling.
- [ ] Request timeout.
- [ ] Input length limit.
- [ ] Cost logging.
- [ ] Basic prompt injection checks.
- [ ] User feedback: thumbs up/down or correction.

Month 4 outcome:

- You can prove whether an AI feature works.
- You can debug why it fails.
- This is a major differentiator in interviews.

## Month 5: Tool-Using Agent Or Workflow

Theme: build controlled automation.

Build project 4:

Choose one:

- GitHub issue assistant
- Support-ticket assistant
- Personal work assistant
- PR review helper
- Customer email assistant

The assistant should use tools such as:

- Search docs
- Read issue/ticket
- Classify priority
- Draft response
- Suggest next action
- Create checklist
- Search codebase

Safety requirements:

- [ ] Human approval before irreversible actions.
- [ ] Max step limit.
- [ ] Tool-call logs.
- [ ] Clear permission boundaries.
- [ ] Graceful failure when uncertain.
- [ ] No hidden autonomous behavior.

Example workflow:

1. User gives a GitHub issue.
2. AI classifies issue type.
3. AI searches docs/code.
4. AI proposes likely files to inspect.
5. AI drafts implementation plan.
6. Human approves.
7. AI generates checklist or draft patch.

Month 5 outcome:

- You understand practical agents as tool-using workflows, not magic autonomy.

## Month 6: Portfolio And Career Positioning

Theme: turn projects into career value.

Prepare 3 case studies:

### Case Study 1: AI Developer CLI

Explain:

- Problem solved
- Architecture
- Prompt design
- Structured output
- Error handling
- Cost handling
- What you learned

### Case Study 2: RAG App

Explain:

- Data ingestion
- Chunking strategy
- Embeddings
- Vector search
- Citations
- Evals
- Failure handling

### Case Study 3: Tool-Using Workflow

Explain:

- Tools available to the model
- Permission model
- Human approval points
- Logging
- Safety boundaries
- Where agents help and where normal code is better

Interview preparation questions:

- [ ] When would you use RAG vs fine-tuning?
- [ ] How do you reduce hallucinations?
- [ ] How do you evaluate an AI feature?
- [ ] How do you handle prompt injection?
- [ ] How do you control LLM API cost?
- [ ] How do you choose a model?
- [ ] How do you design human-in-the-loop workflows?
- [ ] How has AI changed your daily software workflow?

Month 6 outcome:

- You have practical AI projects.
- You can speak like someone who has built real AI features.
- You are positioned for AI-native SWE roles, internal AI initiatives, or indie products.

## Weekly Routine

Target: 7-10 hours per week.

Suggested split:

- 2 hours: focused learning
- 4 hours: building
- 1 hour: testing/evals
- 1 hour: notes/case study
- 1-2 hours: using AI in real work

Minimum viable week:

- 1 concept learned
- 1 small feature built
- 1 note written
- 1 failure captured

## Daily AI Practice Template

Use this when coding:

```md
## Task
What am I trying to build or fix?

## AI Used For
- [ ] Planning
- [ ] Code generation
- [ ] Debugging
- [ ] Test generation
- [ ] Code review
- [ ] Documentation

## What Worked

## What Failed

## What I Verified Myself

## Lesson
```

## Project Backlog

Use this list when you need project ideas.

Beginner:

- [ ] Git commit summarizer
- [ ] PR description generator
- [ ] Resume bullet improver
- [ ] Meeting notes summarizer
- [ ] Error message explainer
- [ ] Test case generator

Intermediate:

- [ ] Chat with docs
- [ ] Chat with PDFs
- [ ] Customer support draft assistant
- [ ] Codebase Q&A assistant
- [ ] AI changelog generator
- [ ] AI bug triage assistant

Advanced:

- [ ] Tool-using GitHub issue assistant
- [ ] PR review assistant with evals
- [ ] Multi-step research assistant
- [ ] AI workflow with human approval
- [ ] Internal knowledge assistant with access controls

## Resource List

Start here:

- Andrej Karpathy: Intro to Large Language Models
- Google Machine Learning Crash Course: LLM and embeddings modules
- OpenAI docs: text generation, structured outputs, embeddings, tool/function calling
- Anthropic docs: prompt engineering, tool use, building effective agents
- Hamel Husain: Your AI Product Needs Evals
- LlamaIndex docs: RAG and context augmentation
- LangChain/LangGraph docs: use after you understand direct API workflows

## What Not To Prioritize Yet

Avoid going too deep into these before you have built the first 3 projects:

- Training models from scratch
- Heavy ML math
- Fine-tuning
- Full LangChain course
- Multi-agent frameworks
- Local GPU hosting
- Research papers as the main learning path
- Kubernetes or advanced AI infrastructure

These are useful later, but they are not the best beginner path for a working software engineer.

## Skill Checklist

### LLM API Basics

- [ ] Make API call
- [ ] Stream response
- [ ] Return JSON
- [ ] Handle errors
- [ ] Handle retries
- [ ] Track cost
- [ ] Store prompts safely

### Prompting

- [ ] Write clear task prompts
- [ ] Use examples
- [ ] Use output schemas
- [ ] Separate system/developer/user instructions
- [ ] Create prompt test cases
- [ ] Track prompt versions

### RAG

- [ ] Parse documents
- [ ] Chunk documents
- [ ] Generate embeddings
- [ ] Store vectors
- [ ] Retrieve chunks
- [ ] Cite sources
- [ ] Evaluate retrieval quality

### Agents And Tool Use

- [ ] Define tool schema
- [ ] Execute tool calls
- [ ] Return tool results
- [ ] Log tool calls
- [ ] Add approval gates
- [ ] Add step limits
- [ ] Handle tool failure

### Production AI

- [ ] Add tracing
- [ ] Add evals
- [ ] Add cost limits
- [ ] Add rate limit handling
- [ ] Add privacy checks
- [ ] Add prompt injection protection
- [ ] Add user feedback

## Progress Log

Use this section weekly.

### Week 1

- Learned:
- Built:
- Failed:
- Fixed:
- Next:

### Week 2

- Learned:
- Built:
- Failed:
- Fixed:
- Next:

### Week 3

- Learned:
- Built:
- Failed:
- Fixed:
- Next:

### Week 4

- Learned:
- Built:
- Failed:
- Fixed:
- Next:

## Personalization Questions

Answer these later to tailor the plan further:

1. What is your current tech stack?
2. How many years of software engineering experience do you have?
3. What type of company/domain do you work in?
4. Is your main goal job safety, salary growth, freelancing, or indie product income?
5. How many hours per week can you realistically spend?
6. Do you prefer backend, frontend, full-stack, devtools, data, or product engineering?

## Final Direction

Your safest path is:

**Stay strong at software engineering, then layer practical AI product engineering on top.**

Do not become only a prompt user. Become the engineer who can design, build, evaluate, debug, and ship AI-powered systems.
