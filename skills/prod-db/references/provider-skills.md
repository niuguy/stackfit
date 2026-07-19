# Official provider skills and evidence routing

Use provider skills as current factual authorities for their own products.
StackFit owns the release decision and must account for provider bias,
production readiness, implementation work, and evidence gaps.

## Canonical skills

| Provider | Official source | Relevant skill | Install command |
|---|---|---|---|
| Cloudflare | <https://github.com/cloudflare/skills> | `cloudflare` | `npx skills add cloudflare/skills --skill cloudflare` |
| Neon | <https://github.com/neondatabase/agent-skills> | `neon-postgres` | `npx skills add neondatabase/agent-skills --skill neon-postgres` |
| Supabase | <https://github.com/supabase/agent-skills> | `supabase` | `npx skills add supabase/agent-skills --skill supabase` |
| Vercel | <https://github.com/vercel-labs/agent-skills> | `vercel-optimize` | `npx skills add vercel-labs/agent-skills --skill vercel-optimize` |

This list records provenance, not product coverage. Verify the repository and
skill name before recommending an installation because provider packaging can
change.

## Routing

### Cloudflare

Use the Cloudflare skill for current D1, Durable Objects, Hyperdrive, Workers,
regional behavior, bindings, limits, observability, and deployment guidance.
Distinguish an edge SQLite-compatible architecture from PostgreSQL rather than
treating D1 as a drop-in Postgres host.

### Neon

Use `neon-postgres` for Postgres compatibility, connection methods, pooling,
branching, autoscaling, scale-to-zero, restore, API, MCP, and supported
development workflows. Neon's skill is retrieval-first; prefer the current
documents it retrieves over copied local facts.

### Supabase

Use `supabase` for the whole platform, not only its Postgres engine. Account for
Auth, Storage, Realtime, Edge Functions, generated APIs, RLS policies, and other
coupling when evaluating whether an existing Supabase application should move.

### Vercel

Use Vercel skills for runtime integration, deployments, regions, observability,
usage, cost, and Marketplace connections. Identify the actual database product
behind a Vercel integration. Do not list “Vercel” as the database engine when
the stored data belongs to Neon, Supabase, Upstash, or another provider.

### Other providers

Prefer an official provider-authored skill. If none exists, use current primary
documentation. Identify third-party skills as third-party, review their source
before use, and do not grant them credentials merely to complete a comparison.

## Fact request pattern

Ask each provider skill the same narrow production questions:

1. Does the product satisfy the release gates and stated hard constraints?
2. Which repository features are incompatible or provider-specific?
3. Which usage dimensions determine cost for the expected launch workload?
4. Which supported APIs or exports expose usage, billing, limits, and health?
5. What are the backup, restore, availability, security, and regional characteristics?
6. What must be configured and verified before production traffic is enabled?
7. What is the documented export or exit path?

Require official source links and a checked date for volatile answers. If the
provider skill cannot support a fact with current evidence, mark it unknown.
