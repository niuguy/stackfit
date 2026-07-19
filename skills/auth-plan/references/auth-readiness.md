# Authentication readiness

Use this reference to decide whether the current auth implementation can ship
and to select the smallest approach that secures the release.

## 1. Release gates

Classify each gate as pass, blocker, or unknown:

| Gate | Production question |
|---|---|
| Credential storage | Are passwords hashed with a current memory-hard algorithm and sane parameters, never encrypted, reversible, or plaintext? |
| Session integrity | Are sessions or tokens unforgeable, expiring, revocable, and invalidated on logout and password change? |
| Transport and cookies | Is auth HTTPS-only with Secure, HttpOnly, and SameSite cookie flags or equivalent token handling? |
| Abuse resistance | Are login, registration, and recovery rate-limited with lockout or throttling against credential stuffing? |
| Account recovery | Is there a safe, tested reset path with expiring single-use tokens and a working email path? |
| Access control | Is every protected route and object checked server-side for both authentication and ownership? |
| Enumeration | Do login and recovery responses avoid revealing whether an account exists? |
| Data ownership | Can user accounts be exported through a documented path if the approach changes later? |
| Runtime fit | Does the session model work on the deployment target (edge, serverless, or long-running)? |
| Operations | Are auth failures, lockouts, and provider status observable after launch? |

## 2. Common prototype findings

Findings that frequently block release in locally developed projects:

- login checks disabled, stubbed, or bypassed for development convenience;
- passwords hashed with a fast digest (MD5, SHA-family) or stored plaintext;
- tokens signed with a hardcoded or committed secret;
- sessions that never expire or survive password changes;
- admin routes protected only by client-side navigation;
- object access checked by authentication but not ownership (IDOR);
- account recovery unimplemented, or implemented without expiring tokens;
- OAuth callback URLs pointing at localhost.

Each is fixable; classify against the gates rather than condemning the
implementation wholesale.

## 3. Solution categories

Compare categories before products:

- **Harden existing auth.** Cheapest when the design is sound and needs named
  fixes. Full data ownership; the project carries all future security work.
- **Framework-native library, own database.** (Auth.js, better-auth, Lucia-style
  session code, framework guards.) Data stays in the project's database; good
  default when `prod-db` selected standard Postgres and requirements are
  password or social login.
- **Managed provider.** (Clerk, Auth0, WorkOS, Firebase Auth.) Fastest to
  production-grade flows, MFA, and SSO; adds a vendor, per-user pricing, and a
  migration cost that grows with the user base. Check the export path before,
  not after, adoption.
- **Platform-coupled auth.** (Supabase Auth, Cloudflare Access for internal
  tools.) Strong default when the platform is already chosen and coupling is
  acceptable; evaluate it with the platform, not against it.

Prefer the category that meets the requirements with the fewest new moving
parts, then choose within it.

## 4. Decision factors

- **User model.** Consumer apps need social login and recovery at ease;
  business customers eventually need SSO and SCIM — check what the candidate
  charges when that day comes.
- **Email dependency.** Verification, magic links, and recovery all require a
  production email path; treat a missing one as a linked blocker, not part of
  the auth product choice.
- **Migration cost.** Importing existing users matters now; exporting hashed
  credentials later matters more. Prefer candidates with documented both-way
  paths.
- **Pricing dimensions.** Monthly active users, total users, organizations,
  and MFA or SSO surcharges — compare dimensions against the expected launch
  scale, not headline free-tier numbers.

## 5. Pre-release verification

- Register, verify, log in, log out, and recover an account end to end in a
  preview environment.
- Confirm session invalidation on logout and password change.
- Confirm protected routes and objects reject other users' access server-side.
- Confirm rate limiting engages on repeated failed logins.
- Confirm recovery emails deliver from the production sending domain.
- Confirm production OAuth callback URLs and cookie flags.
- Record the account-export procedure and test it with a disposable account.
