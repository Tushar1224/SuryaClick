# SuryaClick frontend

The Next.js App Router frontend uses TypeScript and CSS Modules.

## Local development

```sh
npm install
```

Copy `.env.example` to `.env.local` if you need to change the backend URL, then run:

```sh
npm run dev
```

Open `http://localhost:3000`.

## Checks

```sh
npm run lint
npm run typecheck
npm run format:check
npm run build
```

## Route structure

- `src/app/(public)/` contains public-facing routes; the group name does not appear in URLs.
- `src/app/(admin)/admin/` contains admin routes under `/admin`.
- Both groups use the shared shell in `src/components/app-shell.tsx`.

See the root README for environment variable details and full monorepo setup.
