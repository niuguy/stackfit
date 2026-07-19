# Official provider skills and evidence routing

Use provider-authored skills for current facts and implementation details.
StackFit owns the neutral topology decision, cross-provider trade-offs, and
release verification.

## Canonical sources

| Provider | Official source | Relevant skills |
|---|---|---|
| Cloudflare | <https://github.com/cloudflare/skills> | `cloudflare` for platform fit; `wrangler` for deployment and resource management |
| Vercel | <https://github.com/vercel-labs/agent-skills> and <https://github.com/vercel/vercel-plugin> | Use the current framework, deployment, CLI, services, observability, and optimization skill matching the task |
| Neon | <https://github.com/neondatabase/agent-skills> | `neon-postgres` for the production database component |
| Supabase | <https://github.com/supabase/agent-skills> | `supabase` for Postgres plus Auth, Storage, Realtime, Functions, and platform coupling |

Verify repository provenance and skill names before suggesting installation;
provider packaging can change.

## Routing

### Cloudflare

Use `cloudflare` to establish whether Workers, Pages, Containers, Durable Objects,
D1, R2, Queues, Workflows, and related services fit the observed workload. Use
`wrangler` only after Cloudflare is selected and deployment or management is
explicitly requested. Retrieve current runtime limits and product availability
from the documents exposed by the skill.

### Vercel

Use Vercel's official skills to establish framework support, deployment model,
Functions or other compute behavior, regions, previews, domains, observability,
usage, billing, and Marketplace service integration. Use an execution-oriented
deployment or CLI skill only after Vercel is selected and the user requests a
deployment. Identify the actual providers behind Marketplace resources.

### Neon and Supabase

Use these skills for stateful dependencies rather than as generic compute
platform evidence. For Supabase, include coupled Auth, Storage, Realtime,
Functions, generated APIs, and RLS when they are present in the project.

### Other providers

Prefer a provider-authored skill. If none exists, use current primary
documentation. Identify third-party skills as third-party, review their source,
and do not install or grant credentials merely to complete a recommendation.

## Fact request pattern

Ask every candidate platform the same factual questions:

1. Can it run every observed component without unsafe rewrites or state?
2. Which runtime, duration, protocol, region, and scaling constraints matter?
3. How are builds, previews, promotions, migrations, health, and rollbacks handled?
4. Which APIs or exports expose logs, metrics, errors, status, usage, billing,
   limits, and alerts?
5. Which pricing dimensions apply to the expected launch workload?
6. Which required services are native, integrated from another provider, or
   unsupported?
7. What production changes and permissions are required to deploy?
8. What is the documented portability or exit path?

Require official links and checked dates for volatile facts. Mark unsupported
claims unknown rather than filling gaps from memory.
