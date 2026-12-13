# SuryaClick

SuryaClick is a monorepo containing a Next.js frontend and a Python FastAPI backend.

## Requirements

- Node.js 20.9 or newer and npm
- Python 3.11 or newer

## Local development

Start the backend and frontend in separate terminals from the repository root.

### Backend

```powershell
py -3.11 -m venv backend\.venv
backend\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
python -m uvicorn app.main:app --reload --app-dir backend
```

On macOS or Linux, create and activate the environment with:

```sh
python3.11 -m venv backend/.venv
source backend/.venv/bin/activate
python -m pip install -r backend/requirements.txt
python -m uvicorn app.main:app --reload --app-dir backend
```

The API health endpoint is available at `http://127.0.0.1:8000/health`.

### Frontend

```sh
cd frontend
npm install
```

Optionally copy `.env.example` to `.env.local` to configure the API URL. Then start the frontend:

```sh
npm run dev
```

Open `http://localhost:3000`. The home page checks the backend health endpoint and displays its availability.

## Environment variables

| Variable | Service | Default | Purpose |
| --- | --- | --- | --- |
| `NEXT_PUBLIC_API_BASE_URL` | Frontend | `http://127.0.0.1:8000` | Base URL used by the browser to call the API. |
| `CORS_ORIGINS` | Backend | `http://localhost:3000` | Comma-separated frontend origins allowed by the API. |

No secrets are required for local development. Keep credentials and production secrets out of source control; configure them in the deployment environment.

## Branching and pull requests

- `main` is the release-ready branch; `develop` is the integration branch.
- Name task branches `<ISSUE-KEY>/<short-description>` using a kebab-case description. For example:

  ```sh
  git checkout -b "SCRUM-24/Create-repositories-and-branching-strategy" main
  ```

- Open task pull requests into `develop` for integration. Merge release-ready changes from `develop` into `main` through a pull request.
- Pull requests should describe the change, include relevant test steps, pass required checks, and receive review from the relevant code owners.
- Use imperative commit subjects, for example `Add account settings page` or `Fix API timeout handling`.
