# Build 3 starter: inventory utilities

This small, deliberately untyped and untested Python module is a starting point for adding types and tests. It has no external runtime dependencies. It covers lookups, calculations, filtering, validation and mutation; read the functions to establish their behavior before changing them. You may alternatively use your own codebase.

## Setup and baseline

Requires Python 3.10+. From this folder:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements-dev.txt
pyright src/
python -m pytest --cov=src --cov-report=term-missing
```

There are no tests initially, so pytest reports no tests collected and coverage may have no recorded data. Record that as the baseline; do not assume an error count or coverage percentage. Pyright basic mode does not necessarily flag unannotated functions: record what your installed version reports and explain how many public functions have annotations. Add a `tests/` directory and exercise normal behavior and edge cases, then add type annotations without altering the documented behavior unless you identify and document an intentional fix.

Include `RETROFIT.md` with your before/after observations, tests and coverage, and how you used AI. An edge case you verified and covered is valid evidence even if you did not discover an existing bug.
