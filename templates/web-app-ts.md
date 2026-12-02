# [Project name]

[One sentence: what the app does and who uses it.]

## Commands
- Install: `[pnpm install]`
- Dev server: `[pnpm dev]` (port [3000])
- Test all: `[pnpm test]`. One file: `[pnpm test path/to/file.test.ts]`
- Lint: `[pnpm lint]`. Types: `[pnpm typecheck]`. Build: `[pnpm build]`
- Use `[pnpm]` only. Do not create other lock files.

## Layout
- `src/app/` routes and pages. `src/components/` shared UI. `src/lib/` pure helpers, no React imports.
- `src/server/` server-only code. Never import it from a client component.
- `[tests/]` mirrors `src/`. Test file name: `<name>.test.ts[x]`.

## Conventions
- TypeScript strict. No `any`. Use `unknown` and narrow it.
- Components: function components, props typed with a named `Props` type, one component per file.
- Data fetching only in `[src/lib/api.ts]`. Components never call `fetch` directly.
- Errors: throw `AppError` from `[src/lib/errors.ts]`. Do not swallow errors with an empty catch.
- Styling: [Tailwind / CSS modules]. No inline style objects except for dynamic values.

## Rules
- Do not edit `[generated/]`, `[*.gen.ts]` or lock files by hand.
- New dependency? Say why in one line and wait for my yes before adding it.
- No `console.log` left in committed code.
- Env vars: add to `.env.example` with a comment. Never read `process.env` outside `[src/lib/env.ts]`.

## Done means
- `[pnpm lint]`, `[pnpm typecheck]` and `[pnpm test]` pass. Paste the last lines of each.
- New behavior has a test. A bug fix has a test that failed before the fix.

## Gotchas
- [Anything surprising: slow test, flaky e2e, a build step that must run first.]
