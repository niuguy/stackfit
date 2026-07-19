# Launch cost readiness

Use this reference to convert a chosen stack and stated workload assumptions
into a defensible launch cost picture with guardrails.

## 1. Billable dimension map

Typical dimensions by service category; verify each against current official
pricing rather than assuming the category:

| Category | Common billable dimensions |
|---|---|
| Compute/hosting | Requests, execution time or CPU time, memory, concurrency, build minutes, seats |
| Database | Provisioned or active compute, storage, rows or requests, branches, backup retention |
| Object storage | Stored bytes, class, write/read requests, egress bandwidth and destination |
| Auth | Monthly active users, total users, organizations, MFA or SSO surcharges |
| Email | Messages sent, validations, dedicated IPs, log retention |
| Metered APIs (LLM, payments, search) | Tokens or calls, model tier, transaction percentage |
| Observability | Ingested events or bytes, retention, alert channels, seats |
| Network | Egress, cross-region and cross-provider transfer |

Connect every dimension to the workload assumption that drives it. A
dimension no assumption drives is either negligible or an unknown — say
which.

## 2. Free-tier fitness gates

A free or hobby tier is safe for release only when every gate passes:

| Gate | Question |
|---|---|
| Commercial use | Do the tier's terms permit this project's use? |
| Limit behavior | At the limit, does the service throttle, suspend, or bill — and is that acceptable in production? |
| Data safety | Are durability, backups, and retention on the free tier sufficient, and is data preserved if the tier suspends? |
| Idle behavior | Does scale-to-zero, sleeping, or cold start break the user experience or background work? |
| Headroom | Does the expected scenario stay meaningfully below the allowance, not just barely under it? |
| Upgrade path | Is moving to the paid tier a setting change rather than a migration? |

Classify each free tier as safe, usable with named risks, or unsafe. A tier
that silently converts overage into billing is a budget risk; a tier that
suspends at the limit is an availability risk. Name which one applies.

## 3. Estimation discipline

- Estimate three scenarios: low (launch flops), expected, and spike (launch
  succeeds suddenly). The spike scenario exists to size guardrails, not to
  forecast.
- Present ranges and drivers. "Roughly $0–5 on the free tiers; the first real
  bill arrives when X" is more useful than a false-precision total.
- Locate the pricing cliffs: the first paid plan each service forces, the
  overage rate past each allowance, and any minimum commitments or seats.
- Include the cost of settings the project controls: log and backup
  retention, always-on instances, region placement, and duplicate preview
  environments.
- Metered external APIs deserve special attention: an LLM-backed public
  endpoint without limits is the fastest route from free to a large invoice.
- Record an official pricing link and checked date per service; pricing
  changes make undated estimates worthless.

## 4. Guardrail discipline

- Alerts inform; caps stop spend by stopping service. Configure alerts
  everywhere; enable caps only where the outage trade-off is stated and
  accepted.
- Set the first alert threshold near the expected monthly spend and a second
  at the point requiring action, not at round numbers.
- Cap what providers cannot: rate-limit expensive endpoints, enforce
  application-side budgets on metered API calls, cache hot public paths, and
  bound job retries and fan-out.
- Separate billing visibility per environment where the provider allows, so
  preview usage cannot mask production trends.
- Schedule a re-estimate after real usage exists; reconcile the first
  invoices against the assumptions and correct the model.
