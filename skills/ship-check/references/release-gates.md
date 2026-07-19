# Release gates

Use this reference to classify release readiness. Every gate is one of
**pass**, **blocker**, **decision needed**, or **unknown**. Cite repository
evidence for each classification; do not classify from assumptions alone.

## Gate table

| Gate | Production question | Owning skill |
|---|---|---|
| Data | Is the production database chosen, durable, migrated, recoverable, and monitored? | `prod-db` |
| Compute | Is there a chosen production platform that can run every component, including background work? | `deploy-plan` |
| Identity | Does authentication protect real users with production-grade credential, session, and recovery handling? | `auth-plan` |
| Files | Do uploads and generated files live in durable object storage rather than ephemeral local disk? | `storage-plan` |
| Configuration | Are secrets out of source control, scoped per environment, and stored in the platform's secret store? | `env-secrets` |
| Cost | Is the expected launch cost known, are free-tier limits safe, and are spending alerts configured? | `cost-fit` |
| Build | Does a reproducible production build succeed with pinned runtimes and dependencies? | `ship-check` |
| Networking | Are domain, TLS, redirects, CORS, and callback URLs accounted for in production terms? | `deploy-plan` |
| Observability | Are errors, logs, health, and at least one uptime alert reachable after launch? | `deploy-plan` |
| Delivery | Can the release be previewed, promoted, and rolled back repeatably? | `deploy-plan` |

## Classification discipline

- **Pass** requires positive evidence, not the absence of a problem. An empty
  repository area is unknown, not pass.
- **Blocker** is reserved for data loss, credential exposure, silent downtime,
  or unrecoverable failure risks. Style, performance, and refactoring findings
  are not release blockers.
- **Decision needed** means production requires a service or configuration that
  has not been chosen. Route it; do not resolve it inline.
- **Unknown** is an acceptable verdict. Name the missing evidence instead of
  guessing.

## Common prototype findings

Findings that frequently apply to projects developed locally first:

- a SQLite file, in-memory store, or docker-compose database with no production
  counterpart — Data gate, route to `prod-db`;
- `localhost`, hardcoded ports, or `http://` callback URLs in configuration —
  Networking gate;
- committed `.env` files or credential literals in source or git history —
  Configuration gate, route to `env-secrets`, treat as a blocker;
- an `uploads/` directory or other local filesystem writes — Files gate, route
  to `storage-plan`;
- placeholder, disabled, or roll-your-own password auth — Identity gate, route
  to `auth-plan`;
- background work running inside the request process or a dev-only scheduler —
  Compute gate, route to `deploy-plan`;
- no error tracking, health endpoint, or alerting of any kind — Observability
  gate;
- no knowledge of what the stack costs at launch — Cost gate, route to
  `cost-fit`.

An application that is a prototype everywhere is not a failed audit; it is a
decision queue. Report it as the ordered work required to ship.
