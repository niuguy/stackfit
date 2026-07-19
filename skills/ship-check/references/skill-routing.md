# StackFit skill routing

Route each unresolved production decision to the StackFit skill that owns it.
Every routed skill inspects the same repository, follows the same evidence
rules, and is recommendation-only by default.

## Routing table

| Decision | Skill | Typical trigger evidence |
|---|---|---|
| Production database | `prod-db` | Local, embedded, or development-only database; no managed database configured |
| Platform and topology | `deploy-plan` | No deployment configuration, or a platform choice that cannot run the observed workload |
| Authentication | `auth-plan` | Missing, placeholder, or homegrown auth ahead of a public launch |
| File and object storage | `storage-plan` | Uploads or generated files written to the local filesystem |
| Secrets and environments | `env-secrets` | Committed `.env` files, hardcoded credentials, or no environment separation |
| Launch cost and free tiers | `cost-fit` | Stack chosen but expected cost, free-tier fit, and spend alerts unresolved |

## Dependency order

Resolve decisions in this order so later skills can use earlier outcomes:

1. `prod-db` — the data decision constrains the platform.
2. `deploy-plan` — the platform constrains storage, networking, and secrets
   placement. Carries the `prod-db` recommendation rather than repeating it.
3. `auth-plan` and `storage-plan` — resolved against the chosen platform and
   database; either may feed coupling evidence back (for example Supabase Auth
   alongside Supabase Postgres).
4. `env-secrets` — designs the environment layout for the chosen platform and
   services.
5. `cost-fit` — estimates the assembled stack last, when the service list is
   known.

Skip a step when the repository already contains a production-capable choice
for it; record that choice as resolved with its evidence.

## When a skill is unavailable

Name the missing StackFit skill and the decision it owns. Give a conservative
interim assessment from repository evidence and current official documentation,
and mark it provisional. Do not install skills silently and do not substitute a
weaker inline comparison for a skill the user can install.

## Provider skills

The routed skills consult official provider skills and documentation for
current product facts. Ship Check itself does not talk to providers; it owns
the audit, the routing, and the consolidated release verdict.
