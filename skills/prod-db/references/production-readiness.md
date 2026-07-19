# Production database readiness

Use this reference to determine whether the current data layer can ship and to
select the smallest managed database that makes the release safe.

## 1. Repository evidence

Inspect without reading secret values:

- dependency manifests and lockfiles;
- ORM configuration and schemas;
- migration directories and SQL files;
- database client initialization;
- deployment and provider configuration;
- environment-variable names;
- integration tests and architecture documentation.

Look for required capabilities such as PostgreSQL extensions, JSONB, arrays,
RLS, triggers, stored procedures, full-text or vector search, SQLite pragmas,
MySQL-specific syntax, long transactions, connection pooling, read replicas,
generated APIs, realtime subscriptions, and provider-managed auth.

Code establishes compatibility requirements. It does not establish production
traffic, data size, latency, residency, availability, recovery, or budget.

## 2. Release gates

Classify each gate as pass, blocker, or unknown:

| Gate | Production question |
|---|---|
| Persistence | Can data survive process, deployment, host, and regional failures expected for this release? |
| Compatibility | Do schema, queries, transactions, extensions, drivers, and ORM behavior work? |
| Migrations | Is schema history versioned, repeatable, tested, and safe to apply during deployment? |
| Recovery | Are backups or point-in-time recovery available, retained appropriately, and restorable? |
| Security | Are credentials scoped, encrypted in transit, rotated, and kept out of source control? |
| Connections | Does pooling and connection lifecycle fit serverless, edge, container, or long-running compute? |
| Capacity | Are storage, concurrency, throughput, row, query, and request limits compatible with expected launch use? |
| Availability | Does the failure and maintenance model match the required uptime and recovery objectives? |
| Geography | Are application and database regions compatible with latency, residency, and compliance needs? |
| Operations | Are health, metrics, logs, limits, usage, billing, and actionable alerts accessible? |
| Portability | Can schema and data be exported through documented, established methods? |

A local file inside an ephemeral or horizontally scaled runtime normally fails
the persistence and coordination gates. This does not imply that every database
with SQLite semantics fails; assess the deployed service architecture.

## 3. Hard constraints and preferences

Reject a candidate that cannot satisfy a hard compatibility, persistence,
security, residency, compliance, or recovery requirement. Use preferences only
to rank candidates that pass.

For a first release, common preferences are:

- low operational burden;
- compatibility with the existing model and migrations;
- proximity and integration with the deployment runtime;
- predictable low-usage behavior;
- supported backup, monitoring, and alerting;
- a clear growth and export path.

Do not design for speculative global scale. Do not ignore a known launch spike,
regulated workload, strict residency requirement, or contractual recovery goal.

## 4. Cost assessment

Use measured or user-supplied workload assumptions when available. Compare
pricing dimensions rather than copied headline prices:

- provisioned or active compute;
- requests, rows read or written, or execution time;
- storage and backup retention;
- network transfer and region placement;
- branches, replicas, environments, or projects;
- minimum plan commitments and overage behavior;
- operational and migration effort.

A free tier can be appropriate for release only if its durability, limits,
availability, support, and suspension behavior meet the stated requirements.

## 5. Recommendation discipline

Recommend one option that passes the gates with the lowest justified complexity.
State:

- decisive repository evidence;
- assumptions that substitute for missing production facts;
- release blockers unrelated to provider choice;
- why the selected product wins now;
- what future condition would trigger reassessment.

Prefer preserving a suitable current database over creating migration work just
before release.

## 6. Pre-release verification

Require evidence appropriate to the project:

- apply migrations to a disposable production-like database from zero;
- run integration tests against the selected engine and connection method;
- verify concurrent requests, transactions, indexes, and representative queries;
- test deployment-region connectivity and pooling behavior;
- confirm credential separation between development, preview, and production;
- configure health, usage, limit, billing, and failure alerts;
- perform or document a restore test;
- verify the export path and record the rollback procedure.

Use sanitized representative data. Do not copy production or customer data into
a trial without explicit authorization and appropriate controls.
