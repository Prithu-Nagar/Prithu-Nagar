"""Rate limiter for the portfolio.

In-memory storage, on purpose: the deploy runs a single gunicorn worker
(the same rule as the arcade service), so per-process state is shared
by every request — and free-tier restarts simply reset the counters,
which is the honest behaviour to document.
"""

from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    key_func=get_remote_address,
    storage_uri="memory://",
)
