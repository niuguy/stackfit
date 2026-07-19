# Official provider skills and evidence routing

Use provider-authored skills and documentation for current product facts.
StackFit owns the neutral storage decision, cross-provider trade-offs, and
release verification.

## Canonical sources

| Provider | Official source | Relevant skill |
|---|---|---|
| Cloudflare | <https://github.com/cloudflare/skills> | `cloudflare` for R2, Workers bindings, and serving behavior |
| Vercel | <https://github.com/vercel-labs/agent-skills> | Current storage and platform skills for Vercel Blob and Marketplace stores |
| Supabase | <https://github.com/supabase/agent-skills> | `supabase` for Storage together with Auth, RLS, and Postgres coupling |
| AWS | <https://docs.aws.amazon.com/s3/> | S3 official documentation; verify whether an official skill exists |

Verify repository provenance and skill names before suggesting installation;
provider packaging can change.

## Routing

### Cloudflare

Use the `cloudflare` skill for current R2 facts: object and request limits,
S3-API compatibility, egress pricing, public buckets versus Worker-mediated
access, presigned URLs, and event notifications. R2's egress model is often
decisive for publicly served content; verify its current terms rather than
assuming them.

### Vercel

Use Vercel's official skills to distinguish Vercel Blob from Marketplace
storage integrations, and to identify the actual provider behind an
integration. Retrieve current upload size limits, direct-upload support,
serving behavior, and pricing dimensions. Do not list "Vercel" as the storage
product when the objects live with another provider.

### Supabase

Use the `supabase` skill when the project already uses Supabase or `prod-db`
recommends it. Evaluate Storage together with its RLS-based access policies
and transformation features; coupling with Auth and Postgres is both the
benefit and the exit cost.

### S3 and S3-compatible providers

Use official documentation for S3 and for S3-compatible stores. Verify the
compatibility claims of any S3-compatible provider against the operations the
project actually uses — presigned URLs, multipart uploads, lifecycle rules —
rather than trusting the label.

### Other providers

Prefer a provider-authored skill when one exists. Identify third-party skills
as third-party, review their source before use, and never grant credentials
merely to complete a comparison.

## Fact request pattern

1. What are the current object size, request, and bandwidth limits?
2. Which access models are supported: public, signed URL, or mediated routes?
3. Are direct browser uploads supported, and how are they authorized?
4. Which pricing dimensions apply — storage, requests, egress — at the
   expected volume?
5. How are files exported in bulk, and with what tooling?
6. What per-environment isolation and credential scoping is available?

Require official links and checked dates for volatile answers; mark
unsupported claims unknown.
