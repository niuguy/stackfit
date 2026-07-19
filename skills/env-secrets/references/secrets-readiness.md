# Configuration and secret readiness

Use this reference to decide whether a project's configuration is safe to
release and what must change first.

## 1. Release gates

Classify each gate as pass, blocker, or unknown:

| Gate | Production question |
|---|---|
| Source hygiene | Are the working tree and git history free of real credential values? |
| Client boundary | Are server-side secrets excluded from client bundles, public variables, and API responses? |
| Separation | Do development, preview, and production use distinct credentials and configuration? |
| Storage | Are production secrets held in the platform's secret store, not in files or CI logs? |
| Scope | Does each credential carry the least privilege the application needs? |
| Rotation | Is there a known, documented way to rotate every production credential? |
| Logging | Are secret values kept out of application logs, error reports, and CI output? |
| Completeness | Does every environment define every variable the code requires, with no silent fallbacks to development defaults? |

A committed secret is a release blocker regardless of repository visibility.
Private repositories leak through forks, clones, CI logs, and future
publication.

## 2. Detection patterns

Search for exposure without reproducing values in any output:

- tracked files named `.env`, `.env.*`, or containing credential material, in
  the working tree and across git history;
- literals with known issuer prefixes (API keys, tokens, private key headers)
  and high-entropy strings assigned to credential-like names;
- client-exposed variable conventions (framework-specific public prefixes)
  carrying names that suggest secrets;
- connection strings with embedded passwords;
- CI configuration echoing environment contents.

Report matches as name, file, and line only. Distinguish confirmed secrets from
placeholders and test fixtures; a placeholder is only pass-worthy when it is
obviously fake.

## 3. Layout discipline

- Store production secrets in the deployment platform's environment or secret
  store; it provides scoping, encryption, and audit surfaces without new
  infrastructure.
- Give preview and staging environments their own credentials. Sharing
  production credentials with previews is a blocker; sharing development ones
  is a common silent failure.
- Keep one committed `.env.example` naming every required variable with
  placeholder values and a one-line purpose comment.
- Let client code receive only variables explicitly marked public; treat the
  framework's public prefix as a deliberate publishing act.
- Adopt a dedicated secret manager only for an observed requirement such as
  cross-platform sharing, dynamic credentials, or audited access.

## 4. Rotation discipline

- Rotation order follows blast radius: database and cloud-account credentials
  first, then payment and email providers, then low-privilege API keys.
- Rotate by issuing the new credential, deploying it, verifying, and then
  revoking the old one, unless the exposure is active abuse — then revoke
  first and accept the outage.
- History rewriting (filter-repo or a fresh repository) is optional cleanup
  after rotation, worth it mainly before opening the repository to new
  audiences. It is never a substitute for rotation.
- Record for each rotation: issuing service, procedure source, deployments
  updated, verification performed, and revocation time.

## 5. Verification

- Boot each environment and confirm every required variable resolves, without
  printing values.
- Confirm the client bundle contains no server-side secret names or values.
- Confirm a fresh clone plus `.env.example` reaches a working development
  setup.
- Confirm revoked credentials no longer authenticate, from the issuing
  service's own dashboard or API status, not by replaying the credential.
