# File and object storage readiness

Use this reference to decide whether the project's file handling can ship and
to select the smallest service that makes it safe.

## 1. Release gates

Classify each gate as pass, blocker, or unknown:

| Gate | Production question |
|---|---|
| Durability | Do files survive deployments, instance restarts, scaling, and host failure? |
| Consistency | Do all instances see the same files, including in multi-instance or serverless deployments? |
| Access control | Are private files reachable only through authorization — signed URLs or authenticated routes — and are public files deliberately public? |
| Upload safety | Are file size, type, and count limited and validated server-side? |
| Serving | Are files delivered with correct content types, caching, and acceptable latency for their audience? |
| Limits | Do object size, request, and bandwidth limits fit the expected content? |
| Runtime fit | Does the upload path work within the platform's request body and execution limits, using direct uploads when it does not? |
| Separation | Are development, preview, and production files in separate buckets or namespaces? |
| Lifecycle | Can files be deleted when users delete them, with orphaned objects controlled? |
| Portability | Can all objects be exported through documented tooling? |

A local filesystem write inside ephemeral or horizontally scaled compute fails
the durability and consistency gates for runtime data. The same write is
acceptable for build-time assets and disposable temp files that never outlive
a request.

## 2. Classification guidance

- **Build-time static assets** (bundles, images shipped with the app) belong
  to the deployment platform's build and CDN pipeline. Do not move them to
  object storage without a serving reason.
- **Runtime user content** (uploads, avatars, attachments) requires durable
  object storage in almost every production topology.
- **Generated artifacts** (exports, reports, thumbnails) require object
  storage when reused across requests; regenerable request-scoped output may
  stay ephemeral.
- **Temp files** are fine on local disk only when cleaned within the request
  lifetime and under the platform's disk allowance.

## 3. Service selection discipline

- Prefer the object store native to or best integrated with the chosen
  platform; co-location simplifies credentials, latency, and billing.
- Choose S3-compatible APIs when portability is a stated requirement; the API
  is the de facto export path.
- Weigh egress pricing when files are served heavily to end users; zero- or
  low-egress providers change the calculus for public content at volume.
- Use direct-to-storage uploads (presigned or signed upload URLs) when the
  platform's request limits or function duration make proxying uploads
  through the application unsafe.
- Do not add a CDN, image pipeline, or multi-region replication for a first
  release without an observed requirement; note them as growth triggers.

## 4. Cost dimensions

Compare pricing dimensions using expected or user-supplied volume, never
copied headline prices: stored bytes and storage class, write and read
request counts, egress bandwidth and its destination, minimum billable object
sizes or durations, and per-operation fees for lifecycle actions. State the
volume assumptions used.

## 5. Migration and verification

- Inventory existing files before switching the write path; migrate them with
  provider tooling, then update stored paths or URLs in the database
  consistently.
- Upload, retrieve, and delete a file end to end in a preview environment.
- Verify an unauthorized request cannot fetch a private file, and a signed
  URL expires.
- Verify the largest allowed file uploads within platform limits, and an
  oversized file is rejected server-side.
- Verify public files serve with correct content types and caching headers.
- Record the export procedure and bucket-level access policy for each
  environment.
