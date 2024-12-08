"""Project catalog — shared by the HTML pages and the JSON API.

Descriptions and features are taken from each repo's README so the site
never claims something a repo doesn't have.
"""

GITHUB = "https://github.com/Prithu-Nagar"

PROJECTS = [
    {
        "id": "aura",
        "name": "AURA",
        "emoji": "🎙️",
        "tagline": "A secure, modular, voice-controlled AI assistant that runs locally.",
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
        "stack": ["Python", "Web Speech API", "pyttsx3", "psutil", "SQLite", "pytest · Ruff · mypy"],
        "repo": f"{GITHUB}/AURA",
        "public": False,
        "live": None,
        "note": "Private repository — the link opens for anyone with access to it.",
    },
    {
        "id": "arcade",
        "name": "Arcade Games",
        "emoji": "🕹️",
        "tagline": "A Flask browser arcade with solo play and live multiplayer rooms.",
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
            "Operational hygiene — /healthz endpoint, pytest test suite, SECRET_KEY and secure session cookies in deployment",
            "Known limitations documented — rooms reset on restart (one-worker deploy); the free Render tier may sleep",
        ],
        "stack": ["Python", "Flask", "gunicorn", "pytest", "Render"],
        "repo": f"{GITHUB}/Arcade_Games",
        "public": False,
        "live": "https://python-arcade-games.onrender.com/",
        "live_healthy": "https://python-arcade-games.onrender.com/healthz",
        "note": "Private repository — code link requires access; the live site is public.",
    },
    {
        "id": "roadmap",
        "name": "Backend Engineer Roadmap",
        "emoji": "🗺️",
        "tagline": "A day-by-day path from DSA to GenAI, with eight portfolio projects.",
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
            "Release audit (2026-12-07) — all 8 verified READY, tagged v1.0-portfolio: clean-clone CI on Python 3.12 & 3.14 (236 tests), plus live Redis and live PostgreSQL integration checks",
            "Interview-prep phase — mock interviews, timed assessments, resume-bullet drafts tied to verifiable code",
            "GitHub Actions CI across the monorepo",
        ],
        "sub_projects": [
            {"name": "Task Manager REST API", "tech": "Flask + JWT · primary capstone"},
            {"name": "URL Shortener", "tech": "Django/DRF vs FastAPI · HLD design docs"},
            {"name": "Expense Tracker", "tech": "FastAPI + SQLAlchemy + Redis"},
            {"name": "RAG / Agent Prototype", "tech": "LangChain retrieval + agents"},
            {"name": "Rate Limiter", "tech": "Token bucket · Redis Lua"},
            {"name": "Notification System", "tech": "Outbox + worker/queue pattern"},
            {"name": "Chat Application", "tech": "WebSocket rooms · cursor-based history"},
            {"name": "News Feed", "tech": "Cursor pagination · fan-out strategies"},
        ],
        "status": "All 8 projects verified READY (2026-12-07) — tagged v1.0-portfolio: clean-clone CI on Python 3.12 & 3.14, 236 tests, live Redis + live PostgreSQL checks. The RAG live-OpenAI path is an opt-in extra, not part of acceptance.",
        "stack": ["Flask", "Django", "FastAPI", "SQL", "Redis", "GitHub Actions"],
        "repo": f"{GITHUB}/backend-engineer-roadmap",
        "ci_badge": "https://img.shields.io/github/actions/workflow/status/Prithu-Nagar/backend-engineer-roadmap/ci.yml",
        "public": True,
        "live": None,
        "note": None,
    },
    {
        "id": "iiith",
        "name": "IIIT-Hyderabad PG Projects",
        "emoji": "🎓",
        "tagline": "Graded course projects from the post-graduate Data Science program — OOP to ML, Docker and AWS.",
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
]


def project_count() -> int:
    """Shipped projects: every catalog entry that counts itself plus all nested sub-projects.

    A card that is only a display parent (``count_self: False`` — e.g. the
    IIIT-H program) contributes its children but not itself.
    """
    total = 0
    for p in PROJECTS:
        total += len(p.get("sub_projects") or [])
        total += 1 if p.get("count_self", True) else 0
    return total
