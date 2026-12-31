# Frontend scaffold — React + TypeScript + Vite (Cycle 1)

Minimal foundation scaffold authorized under DEVIN-012. This is NOT the
M04 GUI: no RACI grid editing, no workflows, no routing beyond this
shell. Design tokens (`src/styles/tokens.css`) are provisional and are
the P08/P12 review target for contrast, focus visibility, and spacing.

## Commands

```bash
npm ci
npm run dev        # http://localhost:5173, proxies /api -> :8000
npm run typecheck
npm run build
```

## CI note

No Node toolchain is installed on the dev host at Cycle-1 time; the
scaffold is committed unverified-by-build. Add `typecheck`/`build` to
progressive CI gates once a runner image is chosen (see
TESTING_ARCHITECTURE.md gate table).
