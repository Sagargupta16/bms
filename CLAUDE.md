# CLAUDE.md

> Stacks on the workspace root `CLAUDE.md`, which loads by itself. Only what the code does not show.

BMS (Student Management System): a FastAPI and MongoDB REST API for NIT Warangal student profiles. Public repo in maintenance mode, not deployed anywhere.

## Run and check

```
pip install -r requirements-dev.txt
cp config/secrets.yml.example config/secrets.yml   # then fill in the MongoDB values
uvicorn main:app --reload                          # http://localhost:8000, Swagger at /docs
ruff check .
pytest                                             # CI runs these two; no MongoDB needed
```

## Not visible in the code

- CI installs `requirements-dev.lock.txt` (hash-locked, generated) with `--require-hashes --only-binary :all:`, not `requirements-dev.txt`. Renovate does not regenerate the lock: after editing `requirements*.txt`, run the `uv pip compile` command in the lock's header, or CI keeps testing the old pins. On 2026-12-29 the lock was behind on most pins (fastapi 0.139.0 against 0.165.0).

## Gotchas

- `config/secrets_parser.py` opens `config/secrets.yml` by a relative path at import time: run from the repo root. A missing file stops the app at startup; an unreachable MongoDB on a plain `mongodb://` URI only shows on the first query.
- No route checks who is calling. Fix that before building any auth feature on top.
- Passwords are scrypt hashes (`services/auth_service.py`). A value without the `scrypt$` prefix is an old plaintext row and is hashed at its next sign-in.
- The empty root `conftest.py` is what lets `tests/` import `main`: keep it.

## Rules here

- `config/secrets.yml` holds the connection string. It is gitignored; keep it that way.
