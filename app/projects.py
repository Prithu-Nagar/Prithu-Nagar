"""Project catalog — shared by the HTML pages and the JSON API.

Descriptions and features are taken from each repo's README so the site
never claims something a repo doesn't have.

Each catalog entry can carry a ``case`` dict (case-study data) which the
``/projects/<id>`` route renders as an individual technical case study.
Case-study content is kept in this module so the JSON API and the HTML
pages always agree.
"""

from typing import cast

GITHUB = "https://github.com/Prithu-Nagar"

PROJECTS = [
    {
        "id": "aura",
        "name": "AURA",
        "emoji": "🎙️",
        "tagline": "A secure, modular, voice-controlled AI assistant that runs locally.",
        "one_line": "Local-first voice assistant: browser speech-to-text, a whitelisted command router, persistent SQLite memory, and local text-to-speech — no cloud, no telemetry.",
        "description": (
            "Privacy-first by design: speech-to-text runs in the browser (Web Speech API), "
            "replies are spoken locally via pyttsx3, and every memory, log and setting stays "
            "on your machine. A whitelisted command router and path restrictions mean voice "
            "input can't trigger arbitrary shell execution — and there's no telemetry."
        ),
        "features": [
            "Voice in and out — Google Web Speech API (STT) plus pyttsx3 (TTS), with a text-only --text mode for mic-free setups",
            "System monitoring — CPU, RAM, disk, battery and uptime via psutil",
            "Persistent SQLite memory — categories, search, recall; destructive clears need explicit confirmation",
            "Utilities — screenshots, web search, Wikipedia, jokes, repeat mode, media playback",
            "App launcher — notepad, calculator, browser, terminal, file manager, settings (cross-platform)",
            "Security posture — whitelisted commands, no shell execution from voice, restricted paths, no telemetry, SECURITY.md",
            "Ships tested — pytest suite, Ruff lint, mypy type checks, GitHub Actions CI; single-file builds via PyInstaller",
            "Cross-platform — Windows 10/11, macOS 12+, Linux; Python 3.10–3.13",
        ],
        "stack": [
            "Python",
            "Web Speech API",
            "pyttsx3",
            "psutil",
            "SQLite",
            "pytest · Ruff · mypy",
        ],
        "repo": f"{GITHUB}/AURA",
        "public": False,
        "live": None,
        "note": "Private repository — the link opens for anyone with access to it.",
        "case": {
            "overview": (
                "AURA is a modular, voice-controlled assistant that runs entirely on your "
                "machine. You speak a command; the assistant listens through the browser's "
                "Web Speech API, routes it through a whitelisted command layer, does the work "
                "locally (system stats, notes, app launchers, search), and replies through "
                "local text-to-speech."
            ),
            "problem": (
                "Most voice assistants send your microphone input to a cloud service. AURA "
                "starts from the opposite constraint: the assistant must be usable on a "
                "private machine, with no accounts, no cloud round-trip for the core loop, "
                "and no way for a voice command to become arbitrary shell execution."
            ),
            "solution": (
                "A local-first Python assistant with a modular command architecture: speech "
                "input, intent routing, application logic and speech output are separate "
                "modules behind one CLI, and a text-only mode keeps it usable on setups with "
                "no microphone."
            ),
            "architecture": {
                "title": "Voice pipeline",
                "steps": [
                    (
                        "Voice input",
                        "Microphone audio captured in the browser via the Web Speech API",
                    ),
                    (
                        "Speech recognition",
                        "Browser-side STT produces text; nothing is sent to a server",
                    ),
                    (
                        "Intent / command routing",
                        "Whitelisted command router matches intents (timer, note, search, system query)",
                    ),
                    (
                        "Application logic",
                        "psutil for system stats, SQLite for memory, OS calls for app launchers",
                    ),
                    (
                        "Response generation",
                        "Result formatted for spoken or written reply",
                    ),
                    (
                        "Speech output",
                        "pyttsx3 speaks the reply locally; text mode shows it instead",
                    ),
                ],
                "note": ("All stages run on the local machine; the only network calls are opt-in utilities like web search."),
            },
            "implementation": [
                "Command architecture — each capability is a module registered with the router; a misheard command falls back to the text-only path rather than dead-ending.",
                "Memory with a category layer — notes are stored in SQLite with categories so 'remind me' can mean a timed note, a category search, or recalling something saved earlier; destructive clears require explicit confirmation.",
                "System monitoring — CPU, RAM, disk, battery and uptime read through psutil, so a single command returns a snapshot instead of shelling out per metric.",
                "Security posture — voice input can only reach whitelisted commands; restricted file paths; no telemetry; documented in SECURITY.md.",
            ],
            "testing": (
                "pytest suite for the command router and memory layer, Ruff lint and mypy type "
                "checks in CI on GitHub Actions; single-file distribution verified with "
                "PyInstaller builds."
            ),
            "deployment": (
                "Local-first application: no hosted deployment. Runs from source or as a "
                "PyInstaller single-file build on Windows 10/11, macOS 12+ and Linux with "
                "Python 3.10–3.13."
            ),
            "challenges": [
                "Intent routing — the same word ('remind') can mean a timed note, a category search, or recalling a saved memory; the fix was a categorized memory layer with search and recall instead of one flat log.",
                "Local TTS variance — pyttsx3 voices differ per platform, so the text-only mode is first-class rather than a fallback afterthought.",
            ],
            "learnings": [
                "Privacy as an architectural constraint, not a feature: 'your machine is the backend' simplifies the whole design — no accounts, no API keys to leak, no network dependency on the core loop.",
                "A fallback path kept first-class (text-only mode) means a misheard command degrades gracefully instead of failing.",
                "Repository is private on purpose; a sanitized public version with the architecture and command docs is a likely next step.",
            ],
        },
    },
    {
        "id": "arcade",
        "name": "Arcade Games",
        "emoji": "🕹️",
        "tagline": "A Flask browser arcade with solo play and live multiplayer rooms.",
        "one_line": "Three browser games with live multiplayer rooms where the server owns the game state — clients can't fake a win.",
        "description": (
            "Hangman, Word Jumble and Rock Paper Scissors in one Flask application. Play "
            "solo, or grab a room code and challenge someone live — the server owns the game "
            "state, so clients can't fake a win. Deployed on Render behind gunicorn with a "
            "single worker, because rooms live in memory."
        ),
        "features": [
            "Three classic games — Hangman, Word Jumble, Rock Paper Scissors — in a single Flask app",
            "Online multiplayer rooms — share a room code, no accounts, session-based identity",
            "Server-side authoritative state — the server validates every move, so a client can't cheat",
            "Operational hygiene — /health endpoint, pytest test suite, SECRET_KEY and secure session cookies in deployment",
            "Known limitations documented — rooms reset on restart (one-worker deploy); the free Render tier may sleep",
        ],
        "stack": ["Python", "Flask", "gunicorn", "pytest", "Render"],
        "repo": f"{GITHUB}/Arcade_Games",
        "public": False,
        "live": "https://python-arcade-games.onrender.com/",
        "live_healthy": "https://python-arcade-games.onrender.com/health",
        "note": "Private repository — code link requires access; the live site is public.",
        "case": {
            "overview": (
                "A single Flask application hosting Hangman, Word Jumble and Rock Paper "
                "Scissors, with solo play and live multiplayer rooms identified by a shared "
                "room code — no accounts. Deployed as a gunicorn web service on Render."
            ),
            "problem": (
                "Multiplayer browser games are usually built with WebSockets and a realtime "
                "framework. The point here was the opposite: prove that plain Flask can run "
                "authoritative multiplayer sessions with nothing but HTTP, and that the "
                "server can own the state so a client can't declare itself the winner."
            ),
            "solution": (
                "Rooms hold the real game on the server. The browser is a renderer: every "
                "move is submitted as a request and validated against server-side state "
                "before anything changes, so a player can't submit a 'guessed' word or a "
                "fake RPS result. Identity is session-based — create or join with a room "
                "code, nobody makes an account."
            ),
            "architecture": {
                "title": "Request and game-state flow",
                "steps": [
                    (
                        "Player",
                        "Browser submits a move (letter, word, or RPS pick) for a room code",
                    ),
                    (
                        "Flask routes",
                        "Endpoint resolves the room; the game module loads the room's state",
                    ),
                    (
                        "Game logic",
                        "Move validated against authoritative server state (legal? turn? already won?)",
                    ),
                    (
                        "Room state",
                        "In-memory room object holds players, board, status — the single source of truth",
                    ),
                    (
                        "Response",
                        "Server-computed result and updated board returned; the browser re-renders",
                    ),
                ],
                "note": (
                    "No WebSockets, no background workers, no external state store — the "
                    "state lives in process memory, which is why the deploy runs a single "
                    "gunicorn worker."
                ),
            },
            "implementation": [
                "Authoritative state — game rules live in one place (server modules); clients send intentions, never outcomes.",
                "Session-based identity — Flask sessions plus room codes: create a room, share the code, play. No signup, no passwords.",
                "Concurrent rooms — each room is an independent state object, so parallel matches don't share mutable data.",
                "Operational hygiene — /health endpoint for Render, SECRET_KEY and secure session cookies in deployment configuration.",
            ],
            "testing": (
                "pytest suite covering the game logic and the move-validation paths — a "
                "client-supplied result never wins on its own. The /health endpoint lets "
                "the platform (and a public status check on the site) tell when the app is "
                "actually up."
            ),
            "deployment": (
                "gunicorn web service on Render behind a Procfile, with a /health health "
                "check. Single worker because rooms live in memory; the free tier sleeps "
                "after ~15 idle minutes, which the site's live status dot surfaces honestly."
            ),
            "challenges": [
                "No cheat path — every move is re-derived from server state, so winning conditions can only come from the rules engine, not from a client.",
                "Memory-state tradeoff — rooms reset on restart and a single worker is required; this is documented as a known limitation rather than papered over with a distributed store.",
                "Cold starts — the free-tier sleep means the first request after idle can take 20–45s; a UptimeRobot ping to /health keeps it awake in practice.",
            ],
            "learnings": [
                "Plain Flask is enough for authoritative HTTP-based multiplayer — the hard part was deciding what the server owns, not the transport.",
                "Documenting limitations (room reset, free-tier sleep) next to the live demo is more credible than claiming they don't exist.",
                "The deploy story (gunicorn + Procfile + /health + Render) is identical to this portfolio's, which is itself the test that the pattern works.",
            ],
        },
    },
    {
        "id": "roadmap",
        "name": "Backend Engineer Roadmap",
        "emoji": "🗺️",
        "tagline": "A day-by-day path from DSA to GenAI, with eight portfolio projects.",
        "one_line": "A public day-by-day backend engineering lab: eight scoped projects, 236 CI tests, and a release audit you can read in the repo.",
        "description": (
            "A structured, public, day-by-day route to interview-ready backend engineering: "
            "fundamentals and backend through Day 30, databases & distributed systems to 40, "
            "production engineering to 50, GenAI to 60, system-design HLDs to 70, then "
            "interview preparation and capstone integration through Day 90. Every day is logged "
            "honestly, and GitHub Actions CI on the whole monorepo has to stay green."
        ),
        "sub_label": "Inside the roadmap —",
        "sub_suffix": " scoped projects:",
        "features": [
            "Six tracks plus LeetCode — DSA, Python, backend frameworks, SQL, system design, GenAI/RAG",
            "Public day-by-day log through Day 90 — DSA fundamentals → backend → databases & distributed systems → system design & LLD → interview prep",
            "System-design HLDs written alongside each project — URL Shortener, Rate Limiter, Notification System, Chat, News Feed",
            "Eight scoped projects, each a standalone codebase with its own README, tests and honest limitation notes (below)",
            "Release audit — all 8 verified: clean-clone CI on Python 3.12 & 3.14 (236 tests), plus live Redis and live PostgreSQL integration checks",
            "Interview-prep phase — mock interviews, timed assessments, resume-bullet drafts tied to verifiable code",
            "GitHub Actions CI across the monorepo",
        ],
        "sub_projects": [
            {"name": "Task Manager REST API", "tech": "Flask + JWT · primary capstone"},
            {
                "name": "URL Shortener",
                "tech": "Django/DRF vs FastAPI · HLD design docs",
            },
            {"name": "Expense Tracker", "tech": "FastAPI + SQLAlchemy + Redis"},
            {"name": "RAG / Agent Prototype", "tech": "LangChain retrieval + agents"},
            {"name": "Rate Limiter", "tech": "Token bucket · Redis Lua"},
            {"name": "Notification System", "tech": "Outbox + worker/queue pattern"},
            {
                "name": "Chat Application",
                "tech": "WebSocket rooms · cursor-based history",
            },
            {"name": "News Feed", "tech": "Cursor pagination · fan-out strategies"},
        ],
        "status": "All 8 projects verified: clean-clone CI on Python 3.12 & 3.14, 236 tests, live Redis + live PostgreSQL checks. The RAG live-OpenAI path is kept out of acceptance scope.",
        "stack": ["Flask", "Django", "FastAPI", "SQL", "Redis", "GitHub Actions"],
        "repo": f"{GITHUB}/backend-engineer-roadmap",
        "ci_badge": "https://img.shields.io/github/actions/workflow/status/Prithu-Nagar/backend-engineer-roadmap/ci.yml",
        "public": True,
        "live": None,
        "note": None,
        "case": {
            "overview": (
                "A public, day-by-day engineering lab: a 90-day log from DSA fundamentals "
                "through production engineering, GenAI and interview preparation, backed by "
                "eight scoped projects, each a standalone codebase with its own README, "
                "tests and honest limitation notes."
            ),
            "problem": (
                "Learning roadmaps usually end in a wall of notes with no verifiable "
                "output. The constraint here was the opposite: every claim in the log should "
                "point at code that builds clean, passes tests and ships behind CI."
            ),
            "solution": (
                "A monorepo of eight projects — Task Manager (Flask + JWT), URL Shortener "
                "(Django/DRF vs FastAPI), Expense Tracker (FastAPI + Redis), RAG/Agent "
                "prototype, Rate Limiter, Notification System, Chat, News Feed — with "
                "GitHub Actions CI across the whole repo and a written release audit that "
                "records exactly what was verified and when."
            ),
            "architecture": {
                "title": "How the lab is organized",
                "steps": [
                    (
                        "Day-by-day log",
                        "Public log through Day 90 — decisions, dead-ends and fixes, honestly written",
                    ),
                    (
                        "Eight projects",
                        "Each a standalone codebase with its own README, tests and limitation notes",
                    ),
                    (
                        "System-design HLDs",
                        "Design docs written alongside each project (URL Shortener, Rate Limiter, Chat, News Feed, Notification)",
                    ),
                    (
                        "CI matrix",
                        "GitHub Actions runs the whole monorepo on Python 3.12 and 3.14 — 236 tests",
                    ),
                    (
                        "Integration checks",
                        "Live Redis and live PostgreSQL checks in CI, plus clean-clone builds",
                    ),
                    (
                        "Release audit",
                        "Written audit recording which evidence each project met",
                    ),
                ],
                "note": ("'MVP verified' in the repo's release audit describes the recorded acceptance decision — not a claim of production hardening."),
            },
            "implementation": [
                "Testing strategy — 236 project tests across the eight codebases; CI must stay green on every push.",
                "CI/CD workflow — GitHub Actions matrix over Python 3.12 and 3.14, with clean-clone verification so a fresh checkout builds exactly as a newcomer's would.",
                "Database integration — live Redis and live PostgreSQL service checks in CI, not just mocked adapters.",
                "Honest limitation notes — every project records what it does not do (e.g. the RAG live-OpenAI path is kept out of acceptance scope).",
            ],
            "testing": (
                "The whole lab runs as a CI test suite: 236 tests on Python 3.12 and 3.14, "
                "clean-clone builds, and live Redis/PostgreSQL integration checks. The "
                "release audit records all eight projects."
            ),
            "deployment": (
                "The roadmap itself is a public repository — the 'deployment' is the CI "
                "pipeline. Individual projects document their own run instructions; the "
                "release audit ties each acceptance decision to the specific test evidence."
            ),
            "challenges": [
                "RAG retrieval quality — the hardest part: retrieval quality is a judgment call, not a test you can green; the prototype's acceptance scope was defined accordingly.",
                "Keeping CI green across eight codebases on two Python versions — the rule is that a repo stays readable only while its build stays green.",
            ],
            "learnings": [
                "Build first, read second — every scoped project forced real decisions: where auth lives, how an API gets versioned, what actually deserves a cache.",
                "CI from day one. A clean-clone check that fails means the onboarding docs are wrong; that made the docs honest.",
                "The lab is evidence of engineering discipline — the Task Manager and URL Shortener are the ones worth reading directly.",
            ],
        },
        # Case study redirects to each project's README on GitHub
        "case_redirect": {
            "chatty-rooms": {
                "live": "https://chatty-rooms.onrender.com",
                "note": "A real-time web chat application with persistent chat rooms, user authentication, and SQLite-based message history.",
                "readme": "https://github.com/Prithu-Nagar/backend-engineer-roadmap/blob/main/projects/chatty-rooms/README.md",
            },
            "task-manager": {
                "live": None,
                "note": "A complete REST API for task management with user authentication, JWT tokens, and CRUD operations for personal and team task tracking.",
                "readme": "https://github.com/Prithu-Nagar/backend-engineer-roadmap/blob/main/projects/task-manager/README.md",
            },
            "url-shortener": {
                "live": None,
                "note": "A URL shortening service that converts long URLs into short, shareable links with click tracking and analytics dashboard.",
                "readme": "https://github.com/Prithu-Nagar/backend-engineer-roadmap/blob/main/projects/url-shortener/README.md",
            },
            "expense-tracker": {
                "live": None,
                "note": "A personal finance tracker that records income and expenses, categorizes spending, and generates monthly financial reports.",
                "readme": "https://github.com/Prithu-Nagar/backend-engineer-roadmap/blob/main/projects/expense-tracker/README.md",
            },
            "rag-agent-prototype": {
                "live": None,
                "note": "A prototype Retrieval-Augmented Generation system that combines document retrieval with LLM-based question answering over technical blogs.",
                "readme": "https://github.com/Prithu-Nagar/backend-engineer-roadmap/blob/main/projects/rag-agent-prototype/README.md",
            },
            "rate-limiter": {
                "live": None,
                "note": "A token bucket rate limiter that controls API request flow to prevent abuse and ensure fair usage across multiple users.",
                "readme": "https://github.com/Prithu-Nagar/backend-engineer-roadmap/blob/main/projects/rate-limiter/README.md",
            },
            "notification-system": {
                "live": None,
                "note": "A notification delivery system that sends email and in-app alerts via a worker queue pattern with retry and dead-letter handling.",
                "readme": "https://github.com/Prithu-Nagar/backend-engineer-roadmap/blob/main/projects/notification-system/README.md",
            },
            "news-feed": {
                "live": None,
                "note": "A news aggregation platform that fetches articles, implements cursor-based pagination, and supports fan-out strategies for subscriber updates.",
                "readme": "https://github.com/Prithu-Nagar/backend-engineer-roadmap/blob/main/projects/news-feed/README.md",
            },
        },
    },
    {
        "id": "iiit-h",
        "name": "IIIT-Hyderabad PG Projects",
        "emoji": "🎓",
        "tagline": "Graded course projects from the post-graduate Data Science program — OOP to ML, Docker and AWS.",
        "one_line": "Selected academic work from the IIIT-Hyderabad post-graduate Data Science program — ML, Flask backends, Docker and AWS, as graded deliverables.",
        "description": (
            "Project work completed as part of a post-graduate Data Science program at "
            "IIIT Hyderabad: from OOP, DSA and database foundations — a Flask restaurant "
            "backend on MySQL, an e-commerce schema, linked-list task analysis — to "
            "explainable H2O AutoML with Docker batch serving, a Flask loan-eligibility "
            "ML app, Vagrant + AWS virtualisation with load balancers, MongoDB analytics, "
            "and an MLflow-tracked classifier. Each entry below is a graded course "
            "deliverable; the summaries come from the learner's public e-portfolios."
        ),
        "count_self": False,
        "sub_label": "Program deliverables —",
        "sub_suffix": ":",
        "features": [
            "Ten graded deliverables across two program phases — OOP, DSA, databases, a web framework, ML, Docker and AWS",
            "Explainable H2O AutoML on bike rentals — XAI plots and insights — packaged as a Docker container for batch serving",
            "Flask loan-eligibility app — user registration, ML prediction, MySQL persistence for business reporting",
            "Vagrant + AWS — Flask app deployed on a VM, then EC2 target groups behind a load balancer",
            "MongoDB ProductOrder schema + lockdown shipment analysis — pre-processing, PCA & LDA",
            "MLflow-tracked Titanic survival classifier — random forest, hyperparameter tuning, logged metrics",
            "Flask + MySQL restaurant backend — signup/login, vendor product APIs, customer ordering, admin view/edit privileges",
        ],
        "sub_projects": [
            {
                "name": "Explainable H2O ML + Docker Batch Serving",
                "tech": "H2O AutoML · XAI · Docker · Python · Feb 2024",
                "detail": "Explainable H2O model on the bike-rental dataset with plots and insights; Docker container for batch serving of the model.",
            },
            {
                "name": "Flask Loan-Eligibility ML App",
                "tech": "Flask · MySQL · ML · Jan 2024",
                "detail": "Users register and check loan eligibility; the model predicts eligibility and details persist to MySQL for analysis and business reports.",
            },
            {
                "name": "Virtualisation: Vagrant + AWS",
                "tech": "Vagrant · AWS EC2 · LB/TG · Dec 2023",
                "detail": "Flask application on a Vagrant VM, then Linux instances with target groups and a load balancer on AWS.",
            },
            {
                "name": "Product Shipping Analysis",
                "tech": "MongoDB · PCA · LDA · Nov 2023",
                "detail": "ProductOrder database with its required collections, plus lockdown shipment analytics — missing values, PCA and LDA modelling.",
            },
            {
                "name": "Titanic Survival Analysis",
                "tech": "MLflow · Random Forest · Oct 2023",
                "detail": "EDA, random-forest classification with hyperparameter tuning, multiple model versions tracked in MLflow with logged metrics.",
            },
            {
                "name": "Static Website",
                "tech": "HTML · CSS · modular design · Jul 2023",
                "detail": "Three-page static site — implementation and styling in separate files, fonts, images and backgrounds, linked into one site.",
            },
            {
                "name": "Restaurant Backend Web App",
                "tech": "Flask · MySQL · auth APIs · May 2023",
                "detail": "Complete backend: signup/login, vendors add products, customers order, and an admin can view and edit every action.",
            },
            {
                "name": "E-commerce Database",
                "tech": "MySQL · CSV · Python CRUD · Apr 2023",
                "detail": "E-commerce schema populated from CSV data; model-layer queries plus periodic aggregation and analysis saved to a new table.",
            },
            {
                "name": "Task Execution Analysis",
                "tech": "Singly linked list · min/max/avg · Apr 2023",
                "detail": "LinkedList class with create, insert and traverse; execution-time analysis (minimum, maximum, average) over task data.",
            },
            {
                "name": "E-commerce Vendor Management (OOP)",
                "tech": "OOP · inheritance · file I/O · Feb 2023",
                "detail": "Authorized vendors log in and CRUD their own product dictionary — inheritance, abstraction, formatted-text parsing and file I/O.",
            },
        ],
        "stack": ["Python", "Flask", "MySQL", "OOP", "DSA", "HTML/CSS"],
        "repo": "https://www.mygreatlearning.com/eportfolio/prithu-nagar",
        "repo_2": "https://www.mygreatlearning.com/eportfolio/prithu-nagar2",
        "public": True,
        "badge": "IIIT-Hyderabad PG",
        "badge_class": "badge-neutral",
        "link_label": "View e-portfolio",
        "link_label_2": "Phase 2 e-portfolio",
        "live": None,
        "note": "Graded deliverables from the IIIT-Hyderabad post-graduate Data Science program; summaries above are from the learner's public e-portfolios (prithu-nagar and prithu-nagar2).",
    },
    # ---- Standalone portfolio repos (added 2026) ----
    {
        "id": "distributed-url-shortener",
        "name": "Distributed URL Shortener",
        "emoji": "🔗",
        "tagline": "A FastAPI URL shortener with Redis caching, click analytics, and horizontal scaling.",
        "one_line": "Shorten, redirect, track — with write-through Redis caching, atomic counters, and async batched analytics.",
        "description": (
            "A distributed URL-shortening platform built with FastAPI, PostgreSQL and Redis. "
            "Shortens URLs with generated 7-char codes (collision retry on IntegrityError) plus "
            "custom aliases, tracks clicks and analytics, caches the hot redirect path, and is "
            "engineered for horizontal scaling."
        ),
        "features": [
            "URL shortening with generated 7-char codes and optional custom aliases",
            "Expiration — links can carry an expires_at and stop redirecting after",
            "User auth (JWT) and API-key auth for programmatic access",
            "Redis write-through caching of code to long_url with TTL",
            "Atomic click counters and async batched analytics flush",
            "PostgreSQL persistence with SQLAlchemy and Alembic migrations",
        ],
        "stack": ["Python", "FastAPI", "PostgreSQL", "Redis", "SQLAlchemy", "Docker"],
        "repo": f"{GITHUB}/distributed-url-shortener",
        "public": True,
        "live": None,
        "note": "Standalone systems demo — strongest differentiator for backend interviews.",
    },
    {
        "id": "intelligent-document-assistant",
        "name": "Intelligent Document Assistant",
        "emoji": "📄",
        "tagline": "A RAG document assistant with cited answers over uploaded files.",
        "one_line": "Upload documents, chat with them, get cited answers via vector similarity search plus LLM generation.",
        "description": (
            "An AI-powered RAG document assistant enabling users to upload documents, chat "
            "with them, and get cited answers with Retrieval-Augmented Generation. Combines "
            "vector similarity search with LLM-powered generation for contextually relevant "
            "answers with source citations."
        ),
        "features": [
            "Document ingestion for diverse formats",
            "Vector similarity search with pgvector",
            "LLM-powered answers with source citations",
            "Dockerized full-stack deployment",
            "PostgreSQL + Redis backend",
        ],
        "stack": ["Python", "FastAPI", "PostgreSQL", "pgvector", "Redis", "Docker"],
        "repo": f"{GITHUB}/intelligent-document-assistant",
        "public": True,
        "live": None,
        "note": "AI/RAG portfolio piece — needs an LLM API key to run.",
    },
    {
        "id": "llm-experimentation-lab",
        "name": "LLM Experimentation Lab",
        "emoji": "🧪",
        "tagline": "A reproducible workspace for LLM engineering experiments.",
        "one_line": "Prompt engineering, RAG, agents, evaluation and optimization in one lab.",
        "description": (
            "A practical repository for LLM engineering experiments — prompt engineering, "
            "RAG, agents, evaluation, and optimization. Provider selection is driven by "
            "environment variables (OpenAI, Anthropic, local Ollama)."
        ),
        "features": [
            "Prompt engineering experiments",
            "RAG and retrieval experiments",
            "Agent and tool-use experiments",
            "Evaluation and benchmarking",
            "Cost and latency optimization notes",
        ],
        "stack": ["Python", "OpenAI", "Anthropic", "Ollama", "pytest"],
        "repo": f"{GITHUB}/llm-experimentation-lab",
        "public": True,
        "live": None,
        "note": "Learning lab — distinct from intelligent-document-assistant (product).",
    },
    {
        "id": "realtime-chat-platform",
        "name": "Real-Time Chat Platform",
        "emoji": "💬",
        "tagline": "A FastAPI chat platform with presence, typing and read receipts.",
        "one_line": "1:1 and group messaging over WebSockets with presence, typing, read receipts and history.",
        "description": (
            "A FastAPI-based chat platform with WebSocket support for 1:1 and group "
            "messaging, featuring presence indicators, typing notifications, read receipts, "
            "and message history. Built with FastAPI, SQLAlchemy, PostgreSQL, Redis and Celery."
        ),
        "features": [
            "WebSocket-based 1:1 and group messaging",
            "Presence indicators, typing notifications, read receipts",
            "Message history with SQLAlchemy and PostgreSQL",
            "JWT authentication (python-jose)",
            "Redis and Celery for background tasks",
            "Single-worker constraint documented (in-memory ConnectionManager)",
        ],
        "stack": ["Python", "FastAPI", "WebSockets", "PostgreSQL", "Redis", "Celery"],
        "repo": f"{GITHUB}/realtime-chat-platform",
        "public": True,
        "live": None,
        "note": "Code-only demo — chatty-rooms covers live chat on Render.",
    },
    {
        "id": "system-design-lab",
        "name": "System Design Lab",
        "emoji": "🏗️",
        "tagline": "Case studies and runnable implementations of distributed-systems concepts.",
        "one_line": "URL shortener, rate limiter, news feed — designed, implemented, and documented.",
        "description": (
            "A learning repository of system design case studies, runnable Python "
            "implementations of core distributed-systems concepts, and interview "
            "preparation notes."
        ),
        "features": [
            "Case studies for common systems (URL shortener, rate limiter, news feed)",
            "Runnable Python implementations of distributed-systems concepts",
            "Interview preparation notes and trade-off discussions",
        ],
        "stack": ["Python", "System Design", "Distributed Systems"],
        "repo": f"{GITHUB}/system-design-lab",
        "public": True,
        "live": None,
        "note": "Design notes — pairs with distributed-url-shortener as the implementation.",
    },
    {
        "id": "python-async-experiments",
        "name": "Python Async Experiments",
        "emoji": "⚡",
        "tagline": "Hands-on Python concurrency: asyncio, threading, multiprocessing.",
        "one_line": "Runnable minimal examples of Python's async programming ecosystem.",
        "description": (
            "A hands-on repository for learning and experimenting with Python concurrency "
            "primitives: AsyncIO fundamentals, synchronization patterns, and practical "
            "async examples."
        ),
        "features": [
            "AsyncIO fundamentals and patterns",
            "Synchronization primitives (locks, semaphores, queues)",
            "Threading versus multiprocessing comparisons",
            "Runnable minimal examples",
        ],
        "stack": ["Python", "asyncio", "threading", "multiprocessing"],
        "repo": f"{GITHUB}/python-async-experiments",
        "public": True,
        "live": None,
        "note": "Learning repo — concurrency fundamentals.",
    },
    {
        "id": "python-design-patterns",
        "name": "Python Design Patterns",
        "emoji": "📐",
        "tagline": "A catalog of Gang of Four design patterns in Python, each with tests.",
        "one_line": "Creational, structural and behavioral patterns — runnable, tested.",
        "description": ("A catalog of classic Gang of Four design patterns implemented in Python, each with a runnable example and a test."),
        "features": [
            "Creational, structural and behavioral patterns",
            "Runnable example per pattern",
            "pytest suite demonstrating each contract",
            "No framework, no database — pure learning aid",
        ],
        "stack": ["Python", "OOP", "pytest"],
        "repo": f"{GITHUB}/python-design-patterns",
        "public": True,
        "live": None,
        "note": "Reference catalog — learning aid.",
    },
    {
        "id": "advanced-sql-practice",
        "name": "Advanced SQL Practice",
        "emoji": "🗄️",
        "tagline": "PostgreSQL from fundamentals to internals, with runnable queries.",
        "one_line": "A single self-contained path from SELECT to query plans and internals.",
        "description": (
            "A PostgreSQL-focused SQL engineering repository covering fundamentals through "
            "PostgreSQL internals. Shared schema, per-topic explanations, runnable queries, "
            "expected output, performance notes, and interview questions."
        ),
        "features": [
            "Fundamentals through PostgreSQL internals",
            "Shared canonical schema",
            "Runnable queries with expected output",
            "Performance and optimization notes",
            "Interview questions per topic",
        ],
        "stack": ["PostgreSQL", "SQL", "Python"],
        "repo": f"{GITHUB}/advanced-sql-practice",
        "public": True,
        "live": None,
        "note": "SQL engineering reference.",
    },
]

# Projects that have a case-study page (/projects/<id>).
CASE_STUDY_IDS = [p["id"] for p in PROJECTS if p.get("case") or p.get("case_redirect")]

# Projects featured on the homepage, in display order.
FEATURED_IDS = ["arcade", "roadmap", "aura"]


def _by_id():
    return {p["id"]: p for p in PROJECTS}


def get_project(project_id: str):
    return _by_id().get(project_id)


def featured_projects():
    ids = _by_id()
    return [ids[i] for i in FEATURED_IDS if i in ids]


def project_count() -> int:
    """Shipped projects: every catalog entry that counts itself plus all nested sub-projects.

    A card that is only a display parent (``count_self: False`` — e.g. the
    IIIT-H program) contributes its children but not itself.
    """
    total = 0
    for p in PROJECTS:
        sub_projects = p.get("sub_projects") or []
        total += len(cast(list, sub_projects))
        total += 1 if p.get("count_self", True) else 0
    return total
