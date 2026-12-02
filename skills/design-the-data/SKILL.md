---
name: design-the-data
description: Design data models and schemas — conceptual, logical and physical models, entities, attributes, keys, relationships, constraints, indexes, normalization, mapping, validation, migrations, data lifecycle and ownership — delivered as a data design doc with a data dictionary (including data classification) plus DDL or migration files. Use this whenever the user needs tables, a database schema, a data model, an entity design, a migration, a data dictionary, or asks "how should we store this?" — even if they only say "add a field for X", "what tables do we need?", "model this data" or "design the database". Part of LaziqueStack (lazique-stack:design-the-data).
---

# design-the-data — Data Modeling & Schema Design

Design data that stays correct as the system grows: every fact stored once, every rule the data must obey enforced by the database where possible, and every change applied safely.

Data outlives code. A wrong API can be versioned; a wrong schema with millions of rows is expensive to fix. So be precise about keys, constraints, nullability and migration safety.

## Scope

**In scope:** conceptual / logical / physical models, entities, attributes, primary and foreign keys, relationships and cardinality, constraints (NOT NULL, UNIQUE, CHECK, FK actions), indexes, normalization, mapping (source ↔ target, API ↔ storage), validation rules, migrations, data lifecycle (creation, update, archival, deletion, retention), data ownership, data classification.

**Out of scope (recommend instead):**
- Formal ER diagram → `lazique-stack:diagram-this` (always recommend it when there are 3+ entities). Don't draw ER diagrams in this skill.
- API contracts → `design-the-api` (coordinate: note how API resources map to tables).
- Security controls (encryption, access policy) beyond classification → `secure-the-design`.
- Performance/capacity targets → `define-the-quality`.
- Running migrations or touching real databases → never; hand files to the user or `get-it-done`.
- Challenging/validating the model → `qa-what-if`.

## Database target

Use the database and ORM/migration tool the project already uses (look for config, existing migrations, schema files, ORM models). If there is none, use **PostgreSQL** and record that as a Decision. When the target is genuinely undecidable and matters (e.g. document store vs relational is the real question), present the options with a recommendation instead of guessing.

## Conventions

Follow existing naming and patterns first. When there are none, default to: `snake_case` plural table names, surrogate primary keys (`id` — `bigint identity` or `uuid`, pick one and state why), `created_at`/`updated_at` timestamptz, FK columns named `<entity>_id`, money as integer minor units + currency, enums as lookup tables or CHECK constraints (state which). Record defaults as Decisions.

## Method

1. **Gather inputs.** Requirements (reuse FR/NFR IDs), business rules, API design if any, existing schema. Don't re-derive what exists. Ask only for facts that change the model (cardinality the user hasn't stated, retention obligations, multi-tenancy), once, with your proposed answer.
2. **Conceptual model:** the entities and how they relate, in business words.
3. **Logical model:** attributes, types, keys, cardinality, optionality. Normalize to **3NF** by default. Denormalize only with a stated reason (read performance, reporting, history snapshot) recorded as a Decision.
4. **Physical model:** concrete types, constraints, indexes (each index justified by a query or a uniqueness rule — no speculative indexes), FK on-delete behavior, partitioning only if volume demands it.
5. **Business rules in the database:** enforce invariants with constraints where the DB can (uniqueness, ranges, required relations); note rules that must live in application code and why.
6. **Lifecycle & ownership:** who/what creates, updates and deletes each entity; soft vs hard delete; retention and archival; the owning system/team.
7. **Classification:** tag every attribute **Public / Internal / Sensitive / PII**, with retention where known. Unknown retention → Open Question, not a guess.
8. **Migration:** write the schema as a migration in the project's tool (Prisma, Flyway, Alembic, Rails, Liquibase...); otherwise plain SQL with **up** and **down**. For changes to existing tables, design for safety: additive first, backfill, then constrain; avoid long locks; say whether it's backward compatible with running code. Never execute it.
9. **Trace** entities/attributes to requirements; flag requirements with no data to support them.

## Deliverables

Write files in the project (follow existing location/naming; otherwise e.g. `docs/data/` and `db/`):

1. **`<name>-data-design.md`** — overview, conceptual model (in words/tables), entities & relationships, constraints & business rules, indexes with justification, lifecycle & ownership, decisions, assumptions, open questions, traceability, and the **data dictionary**:

   | Entity | Attribute | Type | Null | Key | Constraint | Classification | Retention | Description |
   |---|---|---|---|---|---|---|---|---|

2. **`schema.sql`** or a migration file in the project's tool format (with down/rollback).

For a small change (one column, one table), update the existing schema/migration set and add a short section to an existing design doc instead of creating a new set.

## Chat report

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English).

```
## Data Design: <name>

**Summary:** <database, number of entities, key modeling choices>

### Entities
| Entity | Purpose | Key relationships | Traces |
|--------|---------|-------------------|--------|

### Files
- `path/name-data-design.md` (new | updated)
- `path/migration-or-schema.sql` (new | updated) — not executed

### Key Decisions
- <decision> — Why: <reason>

### Sensitive Data
- <attributes classified PII/Sensitive> — note for `secure-the-design`

### Migration Safety
- <backward compatible? locks? backfill needed? rollback?>

### Assumptions / Open Questions
- ...

### Suggested Next Steps
- `lazique-stack:diagram-this` for the ER diagram
- `lazique-stack:qa-what-if` to challenge the model
```

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:design-the-data`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements and API design; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Decisions:
- Deliverables: <file paths>
- Requirements coverage:
- Constraints:
- Assumptions (unverified):
- Dependencies: <API mapping, diagram-this, secure-the-design for PII>
- Open issues:
- Evidence: <inputs used; migration not executed>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **Conflicting rules** (two requirements imply different cardinality): model the stricter one only if it's safe to relax later; otherwise raise it as a decision for the user.
- **Destructive change needed** (drop/rename column with data): propose a multi-step migration and flag data-loss risk explicitly; never write a single destructive step silently.
- **Unknown volumes:** design normally, note which indexes/partitioning would change with scale, and ask `define-the-quality` for targets.
