"""Editorial content for the portfolio — experience, education, skills,
engineering highlights.

Everything here is drawn from the resume or the repositories linked on the
site; nothing is invented. If a fact can't be verified, it isn't here.
"""

# ---------------------------------------------------------------- experience

EXPERIENCE = [
    {
        "role": "Full Stack LLM Analyst",
        "org": "Accenture",
        "org_url": "https://www.accenture.com/",
        "where": "Pune → Gurugram, India",
        "period": "Dec 2022 — Present",
        "current": True,
        "summary": (
            "Technical owner for an enterprise Python migration: 50+ internal services "
            "rebuilt from legacy stacks, owned end-to-end from parser through deployment."
        ),
        "points": [
            "Technical owner for an enterprise Python migration spanning 50+ services, taking each from parser through deployment.",
            "Built and maintained CBN parsers in Python, YAML and JSON that turn unstructured client data into structured, auditable pipelines.",
            "Owns Jenkins and Docker-based CI/CD pipelines, plus the integration and stability test suites that gate parser releases.",
            "Drives issue resolution end-to-end with Buganizer — root-cause analysis, debugging, and production-readiness checks — with cross-team coordination and minimal service disruption.",
        ],
        "tags": [
            "Python",
            "Enterprise Migration",
            "Jenkins",
            "Docker",
            "CI/CD",
            "CBN Parsers",
        ],
    },
    {
        "role": "DevOps / Backend Intern",
        "org": "Finvolv",
        "where": "Bengaluru, India",
        "period": "Oct 2021 — Sep 2022",
        "current": False,
        "summary": (
            "Automated staging deployments and container orchestration for an early-stage "
            "fintech — 10+ Docker and 5+ Kubernetes workloads managed in staging."
        ),
        "points": [
            "Streamlined CI/CD so staging deployments were automated instead of manual, cutting release turnarounds.",
            "Managed 10+ Docker and 5+ Kubernetes container workloads for staging environments.",
            "Handled backend services supporting the company's financial data products.",
        ],
        "tags": ["Docker", "Kubernetes", "CI/CD", "Backend"],
    },
    {
        "role": "Student Representative, T&P Cell",
        "org": "GL Bajaj Institute of Technology and Management, Greater Noida",
        "where": "Greater Noida, India",
        "period": "Jul 2019 — Jun 2022",
        "current": False,
        "summary": (
            "Peer representative for training and placements — coordinated campus "
            "recruitment with industry partners."
        ),
        "points": [
            "Coordinated campus recruitment drives and placement preparation for the student body.",
            "Acted as the standing student point of contact between faculty and hiring partners.",
        ],
        "tags": ["Leadership", "Communication"],
    },
]

# ---------------------------------------------------------------- education

EDUCATION = [
    {
        "degree": "PG Data Science",
        "school": "IIIT Hyderabad",
        "period": "Graduated May 2024",
        "detail": "Post-graduate program; course deliverables published on the public e-portfolios linked on the Projects page.",
        "link": "https://www.mygreatlearning.com/eportfolio/prithu-nagar",
        "link2": "https://www.mygreatlearning.com/eportfolio/prithu-nagar2",
    },
    {
        "degree": "B.Tech, Computer Science & Engineering",
        "school": "GL Bajaj Institute of Technology and Management, Greater Noida",
        "period": "2018 — 2022",
        "detail": "Graduated with distinction — 8.0 GPA, 2022.",
        "link": None,
    },
]

CERTIFICATIONS = [
    {"name": "Generative AI Leader", "issuer": "Google", "year": "2024"},
    {
        "name": "Neural Networks and Deep Learning",
        "issuer": "DeepLearning.AI / Coursera",
    },
    {"name": "Crash Course on Python", "issuer": "Google / Coursera"},
    {"name": "C for Everyone", "issuer": "University of Texas at Austin / Coursera"},
    {
        "name": "Other coursework — NumPy, Data Collection, Cyber Security",
        "issuer": "Coursera / edX",
    },
]

# ---------------------------------------------------------------- skills

SKILL_GROUPS = [
    {
        "group": "Backend Development",
        "skills": [
            "Python",
            "Flask",
            "Django / DRF",
            "FastAPI",
            "REST APIs",
            "Authentication (JWT, sessions)",
        ],
        "note": "Each used in a scoped project with tests and design docs.",
    },
    {
        "group": "Databases",
        "skills": ["SQLite", "MySQL", "PostgreSQL", "MongoDB", "Redis"],
        "note": "Schema design, CRUD and caching — including live Redis and Postgres checks in CI.",
    },
    {
        "group": "DevOps & Automation",
        "skills": [
            "Jenkins",
            "Docker",
            "Kubernetes",
            "GitHub Actions",
            "Render",
            "System administration basics",
        ],
        "note": "Pipelines owned and operated in enterprise environments.",
    },
    {
        "group": "Applied AI & Data",
        "skills": [
            "RAG (LangChain)",
            "Agent prototypes",
            "H2O AutoML + XAI",
            "NumPy / Pandas",
            "MLflow model tracking",
        ],
        "note": "Applied at project level — a RAG/Agent prototype ships inside the backend lab.",
    },
    {
        "group": "Testing & Engineering Practice",
        "skills": [
            "pytest",
            "Ruff",
            "mypy",
            "Clean-clone CI",
            "System-design HLDs",
            "Release audits",
        ],
        "note": "236 CI tests across the lab's eight projects on Python 3.12 and 3.14.",
    },
]

# ---------------------------------------------------------------- highlights

HIGHLIGHTS = [
    {
        "stat": "236",
        "label": "CI tests, Python 3.12 & 3.14",
        "detail": "GitHub Actions across the eight-project backend lab, including clean-clone verification.",
        "ref": "roadmap",
    },
    {
        "stat": "50+",
        "label": "Enterprise services migrated",
        "detail": "Python migration work as technical owner at Accenture, parser through deployment.",
        "ref": "experience",
    },
    {
        "stat": "3",
        "label": "Backend frameworks in scoped code",
        "detail": "Flask, Django/DRF and FastAPI — each with its own project, tests and HLD docs in the lab.",
        "ref": "roadmap",
    },
    {
        "stat": "8",
        "label": "Scoped backend projects",
        "detail": "Eight scoped backend projects, release-audited.",
        "ref": "roadmap",
    },
]

# ---------------------------------------------------------------- about

ABOUT = [
    (
        "I'm a Python backend engineer. My day job is migrating "
        "50+ internal services at Accenture, owning the parsers and the CI/CD "
        "pipelines around them. My public work is a scoped backend lab: eight "
        "projects, live CI, and a written release audit."
    ),
    (
        "I care about the boring parts that make software reliable: tests that "
        "actually run, clean-clone builds, honest documentation of what a "
        "system cannot do. If the repo doesn't prove it, I don't claim it."
    ),
]


def live_deployments() -> int:
    """Number of live deployments reported by the homepage + /api/stats.

    Single source of truth so the homepage stats and the API never drift.
    Override with the LIVE_DEPLOYMENTS env var.
    """
    import os

    try:
        return int(os.environ.get("LIVE_DEPLOYMENTS", "1"))
    except ValueError:
        return 1
