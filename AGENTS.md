# SuryaClick agent instructions

## Repository structure

- `frontend/` contains the Next.js App Router application (TypeScript, React).
- `backend/` contains the FastAPI application (`backend/app/main.py`).
- Keep frontend and backend changes in their respective directories. Update the root `README.md` when local setup or shared project conventions change.

## Development and validation

### Frontend

Run commands from `frontend/`:

- Install dependencies: `npm install`
- Start development server: `npm run dev`
- Lint: `npm run lint`
- Type-check: `npm run typecheck`
- Check formatting: `npm run format:check`
- Production build and TypeScript check: `npm run build`

Before changing Next.js APIs or conventions, read the relevant documentation shipped with the installed version under `frontend/node_modules/next/dist/docs/`.

### Backend

Create and activate a Python 3.11+ virtual environment, then install dependencies:

```sh
python -m venv backend/.venv
python -m pip install -r backend/requirements-dev.txt
```

Run the API from the repository root with:

```sh
python -m uvicorn app.main:app --reload --app-dir backend
```

The health endpoint is `GET /health`; versioned API routes are mounted under `/api/v1`. Run backend tests from `backend/` with `python -m pytest`.

Run the smallest relevant validation for each change. Do not claim checks passed unless they were run.

## Implementation conventions

- Follow the existing TypeScript, React, Python, and FastAPI patterns in the relevant service.
- Keep changes focused; avoid adding dependencies unless needed.
- For frontend UI work, follow approved wireframes and do not redesign screens.
- Keep configuration in environment variables. Never commit credentials, tokens, or production secrets. Use `frontend/.env.example` for safe frontend variable examples; do not put secrets in `NEXT_PUBLIC_*` variables, which are exposed to the browser.
- Configure allowed frontend origins using the backend's comma-separated `CORS_ORIGINS` environment variable.
- Add or update focused tests when introducing or fixing behavior, using the existing test setup where available.

## Branches and pull requests

- `main` is release-ready; `develop` is the integration branch.
- Use task branches named `<ISSUE-KEY>/<short-kebab-case-description>`, for example `SCRUM-24/Create-repositories-and-branching-strategy`.
- Open task pull requests into `develop`; merge release-ready changes from `develop` into `main` through a pull request.
- Pull requests should describe the change, list relevant validation, pass required checks, and receive review from relevant code owners.
- Use imperative commit subjects, such as `Add account settings page` or `Fix API timeout handling`.
