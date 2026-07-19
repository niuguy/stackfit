# Production deployment readiness

Use this reference to convert repository evidence into a minimal, production-safe
deployment topology.

## 1. Workload inventory

Identify only components supported by evidence:

| Component | Evidence to inspect |
|---|---|
| Web frontend | Framework, rendering mode, assets, build output, runtime APIs |
| API/backend | Entrypoints, ports, protocols, runtime, request duration, health |
| Worker/job | Queue consumers, schedules, retry behavior, idempotency, duration |
| Database | Driver, ORM, schema, migrations, extensions, connection lifecycle |
| Storage | Upload paths, local filesystem writes, object metadata, file size |
| Cache/state | In-memory state, sessions, rate limits, Redis or KV dependencies |
| External services | Auth, email, payments, search, AI, analytics, webhooks |

Do not translate each directory into a service. Preserve the application's actual
runtime boundaries and prefer a modular monolith when possible.

## 2. Release gates

Classify each gate as pass, blocker, or unknown:

| Gate | Production question |
|---|---|
| Build | Is there a reproducible production build with a pinned runtime and dependencies? |
| Runtime | Does the target support required APIs, native modules, protocols, ports, and durations? |
| State | Is persistent state outside ephemeral compute and shared safely across instances? |
| Background work | Can jobs, cron, queues, retries, and long tasks execute with the required guarantees? |
| Data | Is the production database selected, reachable, migrated, recoverable, and monitored? |
| Security | Are secrets scoped, encrypted, separated by environment, and absent from source control? |
| Networking | Are domains, TLS, redirects, callbacks, CORS, egress, and inbound access accounted for? |
| Geography | Do compute and data regions satisfy latency, residency, and compliance requirements? |
| Reliability | Are health checks, timeouts, retries, graceful shutdown, rollback, and failure modes defined? |
| Operations | Are logs, metrics, errors, uptime, limits, usage, billing, and alerts accessible? |
| Delivery | Are preview or staging verification, migrations, promotion, and rollback repeatable? |

## 3. Topology discipline

Use hard gates before preferences. Then prefer:

- compatibility with the existing application over rewrites;
- one compute platform when it can safely host the workload;
- managed stateful services over state inside ephemeral compute;
- co-located compute and data when residency and reliability allow it;
- native preview, rollback, logs, health, usage, and alerting surfaces;
- an explicit exit path using standard runtimes, containers, protocols, or data
  export tools where practical.

Do not add Kubernetes, multiple regions, microservices, service meshes, or custom
orchestration for a first release without an observed requirement.

## 4. Cost assessment

Compare pricing dimensions using expected or measured workload assumptions:

- active or provisioned compute and memory;
- requests, execution duration, CPU time, and concurrency;
- bandwidth and cross-region or cross-provider transfer;
- build minutes, image storage, functions, jobs, and queue operations;
- database, storage, backups, logs, metrics, and retention;
- minimum plan commitments, seats, projects, and environments;
- operational effort and provider count.

Do not copy static headline prices into the recommendation. Cite current official
pricing and state the workload assumptions used.

## 5. Release verification

Require evidence appropriate to the topology:

- run formatting, tests, type checks, and the production build;
- apply migrations to a disposable production-like database;
- create a preview or staging deployment before production;
- verify secrets and callback URLs by environment without printing their values;
- run smoke tests and critical user journeys against the deployed endpoint;
- verify health, logs, errors, metrics, usage, limits, billing, and alerts;
- test background jobs, schedules, webhooks, uploads, and retries when present;
- verify custom domains, DNS, TLS, redirects, and caching;
- record promotion and rollback commands or supported provider actions.

A successful build or deployment URL is not sufficient evidence that the release
is production-ready.
