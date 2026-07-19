# Official provider skills and evidence routing

Use provider-authored skills and documentation for current product facts.
StackFit owns the neutral recommendation: category choice, readiness gates,
migration cost, and release verification.

## Canonical sources

| Provider | Official source | Notes |
|---|---|---|
| Supabase | <https://github.com/supabase/agent-skills>, skill `supabase` | Covers Auth together with Postgres, Storage, and platform coupling |
| Clerk | <https://clerk.com/docs> | Verify whether an official agent skill exists before recommending one |
| Auth0 | <https://auth0.com/docs> | Verify current plan limits and MFA/SSO pricing at execution time |
| WorkOS | <https://workos.com/docs> | Strongest when SSO and directory sync are near-term requirements |
| Auth.js | <https://authjs.dev> | Library, not a vendor; facts are compatibility and adapter support |
| better-auth | <https://better-auth.com> | Library; verify framework and database adapter support |

Provider packaging changes; verify repository provenance and skill names
before suggesting an installation. Where no official skill exists, use current
primary documentation and say so.

## Routing

### Supabase

Use the `supabase` skill when the project already uses Supabase or `prod-db`
recommends it. Evaluate Auth together with RLS policies, generated APIs, and
the Postgres choice — coupling is the point, and also the exit cost.

### Managed providers

Ask each managed candidate the same narrow questions: supported login methods
and MFA, session model and SDK fit for the project's framework and runtime,
user import and export paths including password hashes, pricing dimensions at
the expected launch scale, and operational surfaces (logs, anomaly detection,
status). Do not rely on remembered pricing or limits; both change frequently.

### Libraries

For Auth.js, better-auth, and similar, the facts to verify are framework and
runtime compatibility, database adapter support for the chosen production
database, maintained session and OAuth flows, and the project's own obligation
to configure rate limiting and abuse protection — libraries secure flows, not
deployments.

### Other providers

Prefer a provider-authored skill when one exists. Identify third-party skills
as third-party, review their source before use, and never grant credentials
merely to complete a comparison.

## Fact request pattern

1. Which login methods, MFA, and SSO options are supported today?
2. How are sessions represented, and do they work on the chosen runtime?
3. How are existing users imported, and how are they exported later?
4. Which pricing dimensions apply at the expected launch scale, and what does
   the free tier exclude?
5. What email infrastructure does verification and recovery require?
6. What operational surfaces exist for auth failures and abuse?

Require official links and checked dates for volatile answers; mark
unsupported claims unknown.
