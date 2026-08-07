"""Typed settings, loaded from this folder's own .env (separate from any parent app).

Feature 1 only needs the memory-store DSN, the embedding endpoint, and chunking knobs.
Later features add their own keys to the same .env (placeholders are already present).
"""
from __future__ import annotations

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# agentic-mcq-generation-workflow/.env  (this file lives at backend/settings.py)
_ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=_ENV_FILE, env_file_encoding="utf-8", extra="ignore"
    )

    # Memory store
    postgres_store_dsn: str

    # Embeddings (OpenAI-compatible endpoint)
    embedding_model: str = "openai/text-embedding-3-small"
    embedding_dims: int = 1536
    embedding_base_url: str = "https://openrouter.ai/api/v1"
    embedding_api_key: str = ""

    # Chunking (token-aware; tiktoken cl100k_base)
    chunk_target: int = 400
    chunk_max: int = 550
    chunk_overlap: int = 60

    # Agent LLM (OpenRouter, OpenAI-compatible chat endpoint) — Feature 3
    openrouter_api_key: str = ""
    openrouter_model: str = "anthropic/claude-sonnet-4.6"
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    # The rubric critic uses a STRONGER model than generation (Opus 4.5 vs the generation Sonnet 4.6):
    # the reviewer catches the subtle quality checkpoints a lighter model is lenient on (giveaway
    # option length 2.1/3.2, recall-only 5.1, weak distractors 2.5/5.3). Blank → fall back to
    # `openrouter_model` (single-model deploys keep working).
    critic_model: str = "anthropic/claude-opus-4.5"

    # LLM provider switch (fallback when OpenRouter credits run out). "openrouter" (default) uses the
    # openrouter_* settings above; "proxy" routes generation + critic at an OpenAI-compatible proxy
    # (LiteLLM/Azure, gpt-4o). Additive + reversible — flip LLM_PROVIDER in .env. OpenRouter stays default.
    llm_provider: str = "openrouter"                    # "openrouter" | "proxy"  (env LLM_PROVIDER)
    openai_api_base: str = "http://43.204.71.128:4000"  # env OPENAI_API_BASE
    openai_api_key: str = ""                            # env OPENAI_API_KEY
    openai_model: str = "gpt-4o"                         # env OPENAI_MODEL

    # Operational DBs (Feature 3). Blank → fall back to the memory store DSN (one Neon DB;
    # LangGraph's checkpointer creates its own tables, our schema its own).
    agent_store_dsn: str = ""
    langgraph_checkpoint_dsn: str = ""

    # Run-state backend (API migration → scale). "memory" = in-process dicts/queues (default; dev,
    # CLI, single worker — behavior identical to the pre-migration app). "redis" = cross-process
    # coordinator (driver registry, stop signals, live-event pub/sub) so multiple API + run workers
    # coordinate. Durable history/registry always stay in Postgres.
    run_backend: str = "memory"                          # "memory" | "redis"
    redis_url: str = "redis://localhost:6379/0"          # used only when run_backend == "redis"
    run_job_timeout: int = 3600                          # max seconds a single run-segment RQ job runs

    # Deployment environment. "prod"/"production" hardens the session cookie (https_only) and makes
    # a weak session secret fatal. Any other value (default) is treated as dev.
    env: str = "dev"                                     # maps to env var ENV

    # ── Auth (SSO via OIDC, e.g. Google Workspace) ──────────────────────────────────
    # Auth is ALWAYS mandatory: every protected request must carry a valid SSO session. The app
    # fails fast at boot if the client id/secret are missing (see `require_auth_ready`). Defaults
    # target Google; any OIDC provider works by pointing `oidc_metadata_url` at its discovery doc.
    # NB (dev): set public_base_url = frontend_origin = http://localhost:5173 so the whole OIDC
    # round-trip goes through the Vite proxy and the session cookie is same-origin (otherwise the
    # cookie lands on :5001 and the SPA on :5173 never sends it).
    oidc_client_id: str = ""
    oidc_client_secret: str = ""
    oidc_metadata_url: str = "https://accounts.google.com/.well-known/openid-configuration"
    oidc_allowed_domain: str = ""                        # e.g. "nxtwave.co.in"; blank → any authenticated
    # Admins see ALL generated quizzes (runs); everyone else sees only their own. Comma-separated
    # emails, editable anytime in .env. Enforced at request time (not from the session), so a change
    # takes effect on the next request without needing a re-login.
    admin_emails: str = "bhanuri.pranathi@nxtwave.co.in"
    session_secret: str = "dev-insecure-change-me"       # MUST be set in prod (signs the session cookie)
    public_base_url: str = "http://localhost:5173"       # builds the OIDC redirect_uri (via the Vite proxy in dev)
    frontend_origin: str = "http://localhost:5173"       # post-login redirect + CORS-with-credentials origin
    max_upload_mb: int = 20                              # reject uploads larger than this (memory guard)

    @property
    def is_prod(self) -> bool:
        return self.env.strip().lower() in ("prod", "production")

    @property
    def admin_email_set(self) -> set[str]:
        """Lower-cased set of admin emails (see all runs)."""
        return {e.strip().lower() for e in self.admin_emails.split(",") if e.strip()}

    def is_admin(self, email: str | None) -> bool:
        return bool(email) and email.strip().lower() in self.admin_email_set

    @property
    def auth_configured(self) -> bool:
        """True when OIDC client credentials are present. Auth is always enforced; this only tells
        the app whether it CAN serve login (see `require_auth_ready`)."""
        return bool(self.oidc_client_id.strip() and self.oidc_client_secret.strip())

    def require_auth_ready(self) -> None:
        """Fail-fast at boot: mandatory auth with no OIDC creds — or a weak secret in prod — is a
        misconfiguration the app must refuse to start with, not silently run open."""
        if not self.auth_configured:
            raise RuntimeError(
                "OIDC_CLIENT_ID and OIDC_CLIENT_SECRET are required (auth is mandatory). "
                "Set them in agentic-mcq-generation-workflow/.env — see the SSO setup steps."
            )
        if self.is_prod and self.session_secret == "dev-insecure-change-me":
            raise RuntimeError("SESSION_SECRET must be a strong random value in production.")

    # Where accepted classroom quizzes are written in the parent's structured format.
    # Blank → <repo_root>/generated_quizzes.
    generated_quizzes_dir: str = ""

    # Rubric phase (Feature 4). When a category's rejection-feedback rule reaches this many hits,
    # the referenced checkpoint is auto-refined in memory. Lower it (e.g. 1) to test promotion.
    rubric_promote_threshold: int = 3

    # Feedback retrieval (scalable, non-destructive memory). Controls HOW the learned authoring
    # rules are selected for prompt injection. "frequency" = today's behavior (top-k by hit_count,
    # zero embedding cost); "semantic" = vector-relevance to the current problem; "hybrid" = blend
    # of relevance + proven frequency (recommended once embeddings are backfilled). Ships
    # "frequency" so the feature is inert until you flip it in .env after backfilling.
    feedback_retrieval_mode: str = "frequency"  # "frequency" | "semantic" | "hybrid"
    feedback_semantic_k: int = 8                 # how many rules to inject
    feedback_candidate_limit: int = 200          # vector candidates pulled before re-ranking
    # Hybrid ranking weights (relevance + frequency + recency). Recency off by default — the rule
    # corpus is small, so recency adds noise until it grows.
    feedback_weight_semantic: float = 0.6
    feedback_weight_frequency: float = 0.4
    feedback_weight_recency: float = 0.0
    feedback_recency_half_life_days: int = 30
    # Cosine similarity above which two rules are treated as "the same lesson" — used to evolve
    # in place on write (bump hit_count + record the paraphrase) and to fold existing duplicates.
    # Tuned empirically for text-embedding-3-small: true paraphrases of one lesson cluster around
    # 0.82–0.88, while genuinely distinct rules score lower, so 0.85 catches duplicates without
    # merging distinct rules. Raise it to be more conservative; lower it to merge more aggressively.
    feedback_dedup_similarity: float = 0.85
    feedback_alias_cap: int = 10                 # max paraphrases stored per rule (bounded growth)

    # Latency + cost (Feature 5.1). Independent LLM calls run on a bounded thread pool; critic
    # scoring batches more questions per call (fewer calls + less redundant input).
    llm_max_concurrency: int = 6
    critic_batch_size: int = 8

    # Quality-optimization loops (rubric + variants). The evaluate ⟲ optimize loop now iterates
    # until every applicable checkpoint passes, bounded by this hard ceiling and a no-improvement
    # early stop (a round that fails to reduce the unmet-checkpoint count stops the loop). Was a
    # fixed 2 rounds (the old state.MAX_RUBRIC_ROUNDS / MAX_VARIANT_ROUNDS); raised to give
    # convergence room. Anything still failing after the loop flows to the human gate unchanged.
    rubric_max_rounds: int = 5    # env RUBRIC_MAX_ROUNDS
    variant_max_rounds: int = 5   # env VARIANT_MAX_ROUNDS
    # Cap the output tokens per LLM call. Without this the client requests the model's full 64k
    # default, which (a) can exceed a low OpenRouter balance → HTTP 402, and (b) is far more than any
    # single generation/critic call needs. 16k is ample for a whole-session question pool + variants.
    llm_max_tokens: int = 16000
    # List price for the report's $ ESTIMATE fallback (USD per 1M tokens) — a single flat rate applied
    # to all tokens. Defaults are gpt-4o list price (the generation model, which dominates token
    # volume); override per-deploy via PRICE_INPUT_PER_M / PRICE_OUTPUT_PER_M. The normally-displayed
    # per-run cost is the EXACT OpenRouter balance diff (backend/agent/cost.py); this estimate is only
    # used when that snapshot is unavailable (e.g. under LLM_PROVIDER=proxy).
    price_input_per_m: float = 2.5      # gpt-4o input
    price_output_per_m: float = 10.0    # gpt-4o output
    # USD → INR conversion for displaying cost in Rupees (Feature 5.4). FALLBACK rate, used only when
    # the live FX fetch is unavailable/disabled. The live rate (cost.usd_to_inr_rate()) is preferred
    # so ₹ figures track the drifting rupee value automatically; override here via USD_TO_INR=...
    usd_to_inr: float = 83.5
    # Live USD→INR FX (follow-up to 5.4). fx_live=false pins the fixed usd_to_inr above. The endpoint
    # is free + keyless; the rate is cached fx_cache_ttl_seconds (default 6h — FX moves slowly).
    fx_live: bool = True
    fx_api_url: str = "https://open.er-api.com/v6/latest/USD"
    fx_cache_ttl_seconds: int = 21600

    # Observability (Feature 5.1). LangSmith auto-traces every LangChain LLM call when enabled.
    # Set these in .env; init_tracing() exports them to the env vars LangChain reads.
    langsmith_tracing: bool = False
    langsmith_api_key: str = ""
    langsmith_project: str = "agentic-mcq-workflow"

    # ── Mock Interview (Feature 11) — harvest REAL interview questions from legitimate sources ──
    interview_src_github_enabled: bool = True
    github_token: str = ""               # optional → lifts the GitHub API rate limit (60→5000/hr)
    # Cosine threshold for embedding dedup + cross-source clustering. Calibrated on text-embedding-3-small:
    # identical→1.0, true paraphrases of one question→~0.85, distinct questions→≤0.7, unrelated→~0.2.
    # 0.84 merges reworded duplicates without collapsing distinct questions.
    interview_dedup_similarity: float = 0.84
    tavily_api_key: str = ""             # the Tavily search-extract connector (Part 2). Blank → disabled.
    # Part 2 connector toggles. Tavily is the breadth layer over interview_source_allowlist (covers
    # GeeksforGeeks / AmbitionBox / Glassdoor / Levels / Blind / … legitimately via search, no scraping).
    interview_src_tavily_enabled: bool = True       # effective only when tavily_api_key is set
    interview_src_reddit_enabled: bool = False      # needs a Reddit app credential (below)
    reddit_client_id: str = ""
    reddit_client_secret: str = ""
    reddit_user_agent: str = "nxtwave-mock-interview/1.0"
    # Evidence engine (Part 2). A question publishes only with > min_sources INDEPENDENT domains + a
    # named company + resolving links; under-bar candidates trigger up to research_rounds re-searches.
    interview_min_sources: int = 2
    interview_research_rounds: int = 3
    tavily_max_results: int = 6          # results per Tavily query

    # ── Prerequisite context (Phase 2 — Corrective RAG over prior sessions) ─────────
    prereq_enabled: bool = True          # master switch for injecting prior-session context
    prereq_max_sessions: int = 4         # how many of a session's prerequisites to pull from
    prereq_top_k: int = 3                # chunks retrieved per prerequisite session
    prereq_similarity_floor: float = 0.15  # low on purpose: text-embedding-3-small scores are compressed
                                           # (relevant chunks ~0.2–0.26), so the GRADER is the real gate, not this floor
    prereq_token_budget: int = 1000      # approx-token cap for the whole injected block
    prereq_grader_on_gen_model: bool = False  # flip True to grade on the cheaper gen model (saves ~3×);
                                              # kept False until grading-quality is validated vs the critic (A1)
    prereq_grader_timeout: int = 20      # seconds; a stalled grader falls back instead of blocking generation
    # License-clean company-tagged GitHub repos (spec 10 §F.2 group C, URL-verified). "owner/repo".
    interview_github_repos: list[str] = [
        "llmgenai/LLMInterviewQuestions",
        "amitshekhariitbhu/ai-engineering-interview-questions",
        "amitshekhariitbhu/machine-learning-interview-questions",
        "Devinterview-io/llms-interview-questions",
        "shafaypro/CrackingMachineLearningInterview",
        "khangich/machine-learning-interview",
        "alirezadir/Machine-Learning-Interviews",
        "andrewekhalel/MLQuestions",
        "kojino/120-Data-Science-Interview-Questions",
        "youssefHosni/Data-Science-Interview-Questions-Answers",
        "rbhatia46/Data-Science-Interview-Resources",
        "Sroy20/machine-learning-interview-questions",
        # Round 2 (+14, URL-verified) — spec 10 §F.2
        "chiphuyen/ml-interviews-book",
        "chiphuyen/machine-learning-systems-design",
        "alexeygrigorev/data-science-interviews",
        "zhengjingwei/machine-learning-interview",
        "iamtodor/data-science-interview-questions-and-answers",
        "theainerd/MLInterview",
        "Devinterview-io/data-scientist-interview-questions",
        "Devinterview-io/deep-learning-interview-questions",
        "Devinterview-io/pytorch-interview-questions",
        "Devinterview-io/nlp-interview-questions",
        "Devinterview-io/computer-vision-interview-questions",
        "Devinterview-io/tensorflow-interview-questions",
        "Devinterview-io/statistics-interview-questions",
    ]
    # Verified legitimate domains for the Part-2 Tavily search-extract layer (spec 10 §F.2 A1+A2+A3+B1).
    interview_source_allowlist: list[str] = [
        "tryexponent.com", "datalemur.com", "stratascratch.com", "prachub.com", "interviewquery.com",
        "prepfully.com", "igotanoffer.com", "glassdoor.com", "teamblind.com", "leetcode.com",
        "indeed.com", "interviewing.io", "hellointerview.com", "ambitionbox.com", "geeksforgeeks.org",
        "interviewbit.com", "prepinsta.com", "indiabix.com", "naukri.com", "reddit.com", "medium.com",
        "quora.com", "datascience.stackexchange.com", "stats.stackexchange.com", "stackoverflow.com",
        "datacamp.com", "analyticsvidhya.com", "kdnuggets.com", "towardsai.net", "towardsdatascience.com",
        "tredence.com", "igmguru.com", "vinsys.com", "novelvista.com", "generativeaimasters.in",
        "blockchain-council.org", "amquesteducation.com", "simplilearn.com", "edureka.co",
        "intellipaat.com", "projectpro.io", "turing.com", "springboard.com", "mlstack.cafe",
        "365datascience.com", "builtin.com",
        # Round 2 (+24, URL-verified) — spec 10 §F.2
        "datainterview.com", "huyenchip.com", "deep-ml.com", "finalroundai.com", "hackr.io",
        "mindmajix.com", "knowledgehut.com", "analyticsinsight.net", "freecodecamp.org",
        "machinelearninginterviews.com", "appliedaicourse.com",
        "faceprep.in", "hirist.tech", "upgrad.com", "mygreatlearning.com", "guvi.in", "boardinfinity.com",
        "herovired.com", "almabetter.com", "futurense.com", "theknowledgeacademy.com", "foundit.in",
        "whizlabs.com",
    ]

    # ── Content Currency Audit (Feature 12) — audit a session's artifacts against live docs ──
    # A 5th workflow ("content_audit"). For a user-picked session it gathers the reading material,
    # every generated quiz (classroom/mcq_practice/module_quiz), coding questions, transcript, and
    # slides, then checks each against authoritative sources for staleness and proposes constraint-
    # aware, source-verified replacements. See spec + plan (mighty-squishing-rabbit).
    audit_enabled: bool = True
    # How many FLAGGED items get a deep tool-using investigator agent per run (cost ceiling, alongside
    # audit_verify_max_steps). Items beyond this are reported as "needs review" (logged, never dropped).
    audit_max_verify_items: int = 18     # bounded so Verify completes in reasonable wall-clock (fewer,
                                         # more-specific entities after the scan tweak); rest → "needs review"
    # Max ReAct tool iterations (search_docs / fetch_doc) the investigator agent may take per item.
    audit_verify_max_steps: int = 6
    audit_verify_timeout: int = 60       # seconds per item; a stalled agent → "needs review" (fail-open)
    audit_tavily_max_results: int = 5    # results per audit search (independent of the interview knob)
    audit_slide_extract_enabled: bool = True   # fetch+extract Google-Slides pubembed text; else title-only
    # ── Cross-run cache freshness (Feature 12) — applies to the EXTERNAL documentation/evidence cache
    # ONLY, never portal content (which is re-scanned + re-judged every run). Verdict-dependent TTL: a
    # 'current' fact can go stale, a 'deprecated' one is stable, an 'uncertain' one retries soon, a
    # human-verified one is pinned longest. A cached entity older than its TTL (or a run with
    # force_refresh) is re-investigated on the web.
    audit_ttl_current_days: int = 30
    audit_ttl_deprecated_days: int = 90
    audit_ttl_uncertain_days: int = 5
    audit_ttl_human_verified_days: int = 180
    audit_doc_cache_ttl_days: int = 14         # raw fetched-doc / search-result cache
    # In-run correctness loop (Agree/Disagree → re-judge). Bounds the audit_gate ⟲ refine loop so it
    # always terminates; a lesson recurring this many times is pinned as high-confidence.
    audit_max_refine_rounds: int = 5
    audit_promote_threshold: int = 3
    # PREFERRED authoritative documentation domains for currency checks (official docs first). This is a
    # ranking preference for the investigator agent, NOT a hard filter — relevant articles/resources are
    # allowed, but official docs are trusted most. Extend per-course in .env (AUDIT_SOURCE_ALLOWLIST).
    audit_source_allowlist: list[str] = [
        "docs.python.org", "python.org", "docs.langchain.com", "python.langchain.com",
        "langchain-ai.github.io", "platform.openai.com", "openai.com", "docs.anthropic.com",
        "ai.google.dev", "cloud.google.com", "aws.amazon.com", "learn.microsoft.com",
        "huggingface.co", "docs.llamaindex.ai", "docs.crewai.com", "docs.smith.langchain.com",
        "pytorch.org", "tensorflow.org", "keras.io", "numpy.org", "pandas.pydata.org",
        "scikit-learn.org", "fastapi.tiangolo.com", "docs.pydantic.dev", "flask.palletsprojects.com",
        "streamlit.io", "docs.streamlit.io", "docs.trychroma.com", "qdrant.tech", "weaviate.io",
        "docs.pinecone.io", "github.com", "docs.github.com", "developer.mozilla.org",
        "arxiv.org", "en.wikipedia.org",
    ]

    @property
    def effective_embedding_api_key(self) -> str:
        # Embeddings default to the same OpenRouter endpoint as generation, so a .env that only sets
        # OPENROUTER_API_KEY still ingests — fall back to it when EMBEDDING_API_KEY is blank.
        return self.embedding_api_key or self.openrouter_api_key

    @property
    def agent_dsn(self) -> str:
        return self.agent_store_dsn or self.postgres_store_dsn

    @property
    def checkpoint_dsn(self) -> str:
        return self.langgraph_checkpoint_dsn or self.postgres_store_dsn

    @property
    def quizzes_dir(self) -> str:
        return self.generated_quizzes_dir or str(_ENV_FILE.parent / "generated_quizzes")


settings = Settings()  # import-time singleton; reads .env once
