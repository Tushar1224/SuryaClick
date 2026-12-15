# SuryaClick

SuryaClick is a monorepo containing a Next.js frontend and a Python FastAPI backend.

## Requirements

- Node.js 20.9 or newer and npm
- Python 3.11 or newer

## Local development

Start the backend and frontend in separate terminals from the repository root.

### Backend

Install runtime and test dependencies:

```powershell
py -3.11 -m venv backend\.venv
backend\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements-dev.txt
Copy-Item backend\.env.example .env
python -m uvicorn app.main:app --reload --app-dir backend
```

On macOS or Linux, create and activate the environment with:

```sh
python3.11 -m venv backend/.venv
source backend/.venv/bin/activate
python -m pip install -r backend/requirements-dev.txt
cp backend/.env.example .env
python -m uvicorn app.main:app --reload --app-dir backend
```

The health endpoint is `http://127.0.0.1:8000/health`; the versioned API is mounted at `/api/v1`.
Run the backend tests from the `backend/` directory with `python -m pytest`.

The versioned API has separate router modules for auth, users, catalog, CMS, leads,
dealers, calculator, assistant, virtual room, SEO, analytics, and notifications.
These are extension points; feature endpoints can be added to their corresponding modules.

### Frontend

```sh
cd frontend
npm install
```

Optionally copy `.env.example` to `.env.local` to configure the API URL. Then start the frontend:

```sh
npm run dev
```

Open `http://localhost:3000`. The public home page checks the backend health endpoint and displays its availability. Public routes are grouped under `src/app/(public)/`; admin routes are grouped under `src/app/(admin)/` and mounted under `/admin`. Both groups share the same application shell.

Frontend checks:

```sh
npm run lint
npm run typecheck
npm run format:check
npm run build
```

## Environment variables

| Variable | Service | Default | Purpose |
| --- | --- | --- | --- |
| `NEXT_PUBLIC_API_BASE_URL` | Frontend | `http://127.0.0.1:8000` | Base URL used by the browser to call the API. |
| `APP_NAME` | Backend | `SuryaClick API` | Service name returned by health checks and shown in API docs. |
| `APP_VERSION` | Backend | `0.1.0` | Service version shown by health checks and API docs. |
| `ENVIRONMENT` | Backend | `local` | Deployment environment name. |
| `LOG_LEVEL` | Backend | `INFO` | Python logging level. |
| `API_V1_PREFIX` | Backend | `/api/v1` | Prefix for versioned API routes. |
| `CORS_ORIGINS` | Backend | `http://localhost:3000,http://127.0.0.1:3000` | Comma-separated frontend origins allowed by the API. |

Copy `backend/.env.example` to `.env` for local backend configuration. No secrets are required for local development. Keep credentials and production secrets out of source control; configure them in the deployment environment.

The frontend's safe environment template is `frontend/.env.example`; copy it to `frontend/.env.local` for local overrides. Local `.env` files are ignored by Git. Only variables prefixed with `NEXT_PUBLIC_` are exposed to browser code; do not put secrets in them.

## Branching and pull requests

- `main` is the release-ready branch; `develop` is the integration branch.
- GitHub Actions runs independent frontend and backend checks on pull requests targeting `main` or `develop`, and on pushes to either branch. Configure branch protection to require both `Frontend checks` and `Backend checks` before merging.
- The frontend CI job checks formatting, lint, TypeScript, dependency vulnerabilities, and the production build. The backend CI job checks formatting, lint, dependency vulnerabilities, and tests using synthetic test configuration.
- Connect the Vercel project to this repository for frontend deployments: use `develop` for development/preview deployments and reserve `main` for production when production deployment is enabled. GitHub Actions validates changes but does not deploy.
- Branch protection could not be enabled for this private repository with its current GitHub plan; GitHub requires a Pro upgrade or public repository for protected branches/rulesets.
- Name task branches `<ISSUE-KEY>/<short-description>` using a kebab-case description. For example:

  ```sh
  git checkout -b "SCRUM-24/Create-repositories-and-branching-strategy" main
  ```

- Open task pull requests into `develop` for integration. Merge release-ready changes from `develop` into `main` through a pull request.
- Pull requests should describe the change, include relevant test steps, pass required checks, and receive review from the relevant code owners.
- Use imperative commit subjects, for example `Add account settings page` or `Fix API timeout handling`.
