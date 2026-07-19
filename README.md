# StackFit Skills

StackFit is a provider-neutral Agent Skills repository for making production
service decisions when an application is ready to launch. It inspects the
repository, checks what production requires, then composes current guidance from
official provider skills such as Cloudflare, Neon, Supabase, and Vercel.

StackFit does not maintain a provider catalog, copy volatile prices, or replace
provider-specific skills. It owns the neutral recommendation workflow:
current-state discovery, production requirements, hard constraints, evidence
quality, service composition, and release verification.

## Skills

- `prod-db` recommends one production database for a project
  that is about to ship.
- `deploy-plan` recommends a minimal production deployment
  topology and the services needed to operate it.

## Install

Install every StackFit skill from a clone:

```sh
npx skills add .
```

Or install one skill:

```sh
npx skills add . --skill prod-db
npx skills add . --skill deploy-plan
```

Or copy `skills/prod-db` into the skills directory used by
your agent.

Install the official provider skills that are relevant to the comparison:

```sh
npx skills add cloudflare/skills --skill cloudflare
npx skills add cloudflare/skills --skill wrangler
npx skills add neondatabase/agent-skills --skill neon-postgres
npx skills add supabase/agent-skills --skill supabase
npx skills add vercel-labs/agent-skills --skill vercel-optimize
npx skills add vercel-labs/agent-skills --skill vercel-deploy-claimable
```

Provider skills are optional. When one is unavailable, StackFit uses current
official documentation and identifies the missing provider skill rather than
silently installing it.

## Use

Example prompts:

```text
Use $prod-db to recommend a production database before I release this project.

We are ready to deploy. Check whether the current development database is safe for production and recommend what to use.

Choose between Neon Postgres, Supabase Postgres, and Cloudflare D1 for this project's production release.

Use $deploy-plan to inspect this project and suggest the production services and deployment topology for release.

Should this app ship on Cloudflare, Vercel, or another platform? Recommend a stack but do not deploy it yet.
```

The current database is retained when it is production-safe and fits the release
requirements. A local or development-only database is treated as implementation
evidence, not as a production default.

## Repository layout

```text
skills/
  prod-db/
    SKILL.md
    agents/openai.yaml
    references/
      production-readiness.md
      provider-skills.md
  deploy-plan/
    SKILL.md
    agents/openai.yaml
    references/
      deployment-readiness.md
      provider-skills.md
scripts/
  validate_skills.py
```

## Validate

```sh
python3 scripts/validate_skills.py
```

StackFit is recommendation-only by default. It must not connect to production,
read secret values, create provider resources, deploy, or change application code
unless the user explicitly requests implementation.
