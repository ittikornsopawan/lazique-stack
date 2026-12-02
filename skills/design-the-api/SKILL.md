---
name: design-the-api
description: Design APIs and integrations — endpoints, methods, request/response contracts, data types, headers, authentication/authorization, error codes, validation, pagination, filtering/sorting, idempotency, versioning, timeouts/retries, integration mapping and flow — delivered as an OpenAPI 3.1 spec plus a short design doc. Use this whenever the user needs an API contract, endpoint list, webhook or integration between systems, wants to expose or consume data over HTTP, connect two services, or asks "what should the API look like?" — even if they only say "we need an endpoint for X", "integrate with Y" or "write the swagger". Part of LaziqueStack (lazique-stack:design-the-api).
---

# design-the-api — API & Integration Design

Define the contract between systems precisely enough that both sides can build against it without talking to each other.

A contract is only useful if it is unambiguous: every field typed, every error defined, every edge (empty list, duplicate request, timeout) decided. Ambiguity in an API becomes integration bugs later, on both sides.

## Scope

**In scope:** endpoints and resources, HTTP methods, request/response bodies, data types and formats, headers, authN/authZ, error codes and error model, input validation rules, pagination, filtering/sorting, idempotency, versioning, timeouts/retries, integration mapping (field ↔ field between systems), integration flow, OpenAPI.

**Out of scope (recommend instead):**
- Database schema / persistence model → `design-the-data` (coordinate: API resources ≠ tables; note the mapping you assume).
- Deep threat modeling and security controls beyond the API surface → `secure-the-design`.
- Numeric performance/availability targets → `define-the-quality`.
- Implementing the API → `get-it-done`.
- Validating/challenging the spec → `qa-what-if` (always the recommended next step).

## Style

Default to **REST/JSON with OpenAPI 3.1**. Use GraphQL, gRPC, webhooks or event-driven contracts (AsyncAPI) when the user asks for them or the existing system already uses them — consistency with what exists beats personal preference.

## Conventions

First look for existing API conventions in the project (existing specs, routes, error handlers, client code) and follow them. Only when none exist, use these defaults and record each as a Decision so it can be changed knowingly:

- **Errors:** RFC 9457 `application/problem+json` (`type`, `title`, `status`, `detail`, `instance`, plus `errors[]` for field validation).
- **Pagination:** cursor-based (`?limit=&cursor=` → `next_cursor`); offset only for small, stable admin lists.
- **Versioning:** URL path `/v1`.
- **Idempotency:** `Idempotency-Key` header on POSTs that create resources or move money; define what a replayed key returns.
- **Naming:** plural nouns for collections, `snake_case` JSON fields, ISO 8601 UTC timestamps, string IDs, money as integer minor units + currency code.
- **Auth:** state the scheme explicitly (e.g. OAuth2 bearer / API key) and the permission each operation needs.

## Method

1. **Gather inputs.** Requirements (reuse FR/NFR IDs), the solution context from `get-it-done`, any data model from `design-the-data`, existing APIs. Don't redo analysis that exists. Ask only for facts that change the contract (who the consumers are, sync vs async, an external system's fixed format), once, with your proposed answer.
2. **Model resources and operations** from the use cases, not from database tables.
3. **Define each operation fully:** method + path, purpose, auth/permission, path/query/header params, request schema, response schemas per status code, errors, validation rules, idempotency, pagination/filter/sort where it returns lists.
4. **Integrations:** for each external system, describe the flow (who calls whom, sync/async, retries, timeouts, what happens on partial failure) and a field mapping table.
5. **Decide the edges:** empty results, not found vs forbidden, duplicate submissions, concurrent updates (ETag/`If-Match` if relevant), large payloads, rate limiting.
6. **Trace** each operation to the requirement it serves; flag requirements with no operation.
7. **Write the files** and make sure the YAML is well-formed. Formal validation and challenge belong to `qa-what-if` — recommend it rather than declaring the spec correct.

## Deliverables

Write files in the project (follow existing location/naming; otherwise e.g. `docs/api/`):

1. **`<name>.openapi.yaml`** — OpenAPI 3.1: `info`, `servers`, `security`, `paths`, reusable `components` (schemas, parameters, responses, securitySchemes), examples for main requests/responses.
2. **`<name>-api-design.md`** — the human view: overview, consumers, auth model, error model, conventions and decisions, integration flows and field mappings, edge-case decisions, traceability, open questions.

For a tiny change (one endpoint added to an existing spec), update the existing spec in place instead of creating new files.

## Chat report

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English).

```
## API Design: <name>

**Summary:** <style, consumers, auth, number of operations>

### Endpoints
| Method | Path | Purpose | Auth | Traces |
|--------|------|---------|------|--------|
| POST | /v1/quotes | Create quote | sales:write | FR-01 |

### Files
- `path/name.openapi.yaml` (new | updated)
- `path/name-api-design.md` (new | updated)

### Key Decisions
- <decision> — Why: <reason / convention followed>

### Assumptions
- <assumption>

### Open Questions
- <question> — Affects: <operations>

### Dependencies
- <e.g. needs `design-the-data` for X; consumer team must confirm Y>

### Suggested Next Step
- `lazique-stack:qa-what-if` to validate and challenge the contract
```

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:design-the-api`): stay in scope, don't invoke other skills automatically, recommend the next one, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements and data model; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Decisions:
- Deliverables: <file paths>
- Requirements coverage:
- Constraints:
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <inputs used; spec not yet validated by qa-what-if>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **External system's contract unknown:** design your side against a clearly marked assumed contract, list it as an Open Question, and keep the mapping isolated so it is cheap to change.
- **Conflict with an existing API convention:** follow the existing convention and note the trade-off, unless the user asked to change it.
- **Data model not ready:** define API schemas independently, note the assumed mapping, and flag the dependency on `design-the-data`.
