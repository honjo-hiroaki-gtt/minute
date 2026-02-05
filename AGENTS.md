# Repository Guidelines

## Primary Directive

- Think in English, interact with the user in Japanese.

## Project Structure & Module Organization

- `frontend/` Next.js 14 UI; API client config in `frontend/openapi-ts.config.ts`; npm scripts in `package.json`.
- `backend/` FastAPI service (`backend/main.py`), routes in `backend/api/`, templates in `backend/templates/`; migrations live in `alembic/`.
- `worker/` queue consumer + transcription/LLM pipeline (`worker/worker_service.py`, `ray_recieve_service.py`).
- `common/` shared domain logic (auth, audio utils, prompts/LLM helpers, DB settings).
- `tests/` pytest suite; some cases read fixture JSON under `.data/`. Infra lives in `terraform/`; diagrams in `minute_architecture_diagram.png` and `minute_database_schema.png`.

## Build, Test, and Development Commands

- `cp .env.example .env` then `docker compose up --build` to start the full stack (frontend :3000, backend :8080, worker, Postgres :5432, Localstack).
- `make run_watch` for live-sync dev containers; `make stop` tears them down.
- `make run_frontend` / `make run_backend` / `make run_worker` to run services directly from the host (expects local deps).
- `make test` runs the Python test suite; `poetry run pre-commit run --all-files` applies Ruff/Prettier hooks.
- Frontend-only: `cd frontend && npm run dev` for hot reload, `npm run lint`, `npm run openapi-ts` after the API is up to refresh typed clients.

## Coding Style & Naming Conventions

- Python: Ruff enforces lint + format (line length 120, target Python 3.12). Prefer type hints, snake_case for functions/vars, PascalCase for classes. Keep imports ordered (isort via Ruff).
- JavaScript/TypeScript: ESLint + Prettier (Tailwind plugin) format code; React components in PascalCase files, hooks named `useSomething`. Avoid unchecked `any`; prefer typed API responses.
- Commit messages follow conventional commits (`feat`, `fix`, `chore`, etc.) as seen in git history.

## Testing Guidelines

- Tests live in `tests/` and are pytest-based. Run `make test`; add `ALLOW_TESTS_TO_ACCESS_PAID_APIS=1` in `.env` to enable paid-provider checks.
- Some integration tests expect preprocessed transcripts under `.data/`; keep file names aligned with the test expectation (see `tests/test_queues_e2e.py` for routing).
- Name new tests `test_<feature>.py`; mirror package paths and use fixtures in `tests/utils.py` where possible.

## Commit & Pull Request Guidelines

- Write small, purposeful commits using conventional prefixes; include what and why. Squash only if it improves clarity.
- PRs should include: a short summary, linked issue/reference, steps to reproduce/test (`make test`, `npm run lint`, etc.), and screenshots/GIFs for UI changes.
- Call out new env vars, migration steps, or data requirements in the PR description. Keep PRs focused on one concern to ease review.

## Security & Configuration Tips

- Never commit secrets; populate `.env` locally and in vault/SSM for deployments. Keep keys like `SENTRY_DSN`, `POSTHOG_API_KEY`, and cloud credentials out of code.
- Local queues/storage run through Localstack; ensure endpoints match `.env.example` when running offline. Limit access to production data when debugging locally.
