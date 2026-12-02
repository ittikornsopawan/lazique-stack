---
name: secure-the-design
description: Design security in before it's built — security requirements, threat modeling (STRIDE per trust boundary), risk identification and rating, authentication, authorization, privacy, data protection, access control, trust boundaries, security controls, secure communication, secrets management and auditability — for software, business processes, information handling and operations, with relevant compliance (PDPA, GDPR, PCI-DSS, etc.) flagged. Use this whenever the user is designing or changing something that handles personal or sensitive data, money, logins, permissions, integrations or admin access, or asks "is this secure?", "what could go wrong security-wise?", "who should be allowed to do X?", "do we need to worry about PDPA?" — even if security isn't the main topic. Part of LaziqueStack (lazique-stack:secure-the-design). Design-level; not a code scanner or pentest.
---

# secure-the-design — Security Design & Risk Prevention

Find how the design could be abused or leak, and decide the controls before anything is built — when fixing it is cheapest.

Security effort should follow risk: protect what matters most against the threats most likely to hit it. A long generic checklist hides the three issues that actually matter, so prioritize ruthlessly and explain why each control is there.

## Scope

**In scope:** security requirements, threat modeling, risk identification and rating, authentication, authorization and access control, privacy and data protection, trust boundaries, security controls, secure communication, secrets management, logging and auditability, relevant compliance obligations. Applies to software, business processes (approvals, payments, handling of documents), information handling and operations.

**Inputs you may review:** designs, API specs, data models, architecture notes, configuration files and policies the user provides or that are directly relevant in the project.

**Out of scope:**
- Code-level vulnerability scanning, SAST, penetration testing, exploit development → say so and suggest dedicated tooling or a security review of the implementation.
- Legal advice. Compliance is flagged as "likely relevant", with the main controls it implies, and the user is pointed to legal/compliance to confirm.
- Implementing controls → `get-it-done`; API contract details → `design-the-api`; schema → `design-the-data`.
- Testing the controls → `qa-what-if` (challenge) and `show-me-proof` (evidence).

## Method

1. **Understand what's being protected.** From the inputs (reuse requirement IDs and any data classification from `design-the-data`): the assets (data, money, accounts, reputation, availability), who the actors are (users, admins, partners, attackers, insiders), and how data flows. Ask only for facts that change the risk picture (internet-facing or internal? who are the admins? what data exactly?), once, with your proposed answer.
2. **Draw the trust boundaries.** Wherever data or control crosses between parties with different trust (browser ↔ server, service ↔ third party, staff ↔ customer, department ↔ department), list it.
3. **Model threats with STRIDE per boundary:** Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege. Keep only threats that are plausible for this context. For non-software processes, use **Asset → Threat → Control** in plain business terms (e.g. "approval email forged → payment released").
4. **Rate each risk** with Likelihood × Impact, each **H/M/L**, and a short basis. Rate the risk as it stands without the proposed control.
5. **Choose controls** proportionate to the risk: prevent first, then detect and respond. Cover, as relevant: authN (method, MFA, session lifetime), authZ (roles/permissions, least privilege, object-level checks), input validation, encryption in transit/at rest, secrets handling (never in code/repos, rotation), logging and audit trail (who did what, tamper-resistant, no secrets/PII in logs), rate limiting/abuse prevention, backup and recovery, separation of duties for sensitive actions.
6. **Privacy & data protection:** minimize what's collected, define retention and deletion, restrict access to PII/Sensitive data, consent and purpose where personal data is involved.
7. **Compliance flags:** when data or activity triggers a known regime (personal data of people in Thailand → PDPA; EU residents → GDPR; card data → PCI-DSS; health data → sector rules), flag it as likely relevant, list the key controls it implies, and recommend confirmation with legal/compliance.
8. **Write security requirements** as checkable statements (`SEC-01` ...) traced to the threats they address, so `qa-what-if` and `show-me-proof` can test them.

## Report format

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English). Put the highest risks first.

```
## Security Design: <system/process>

**Summary:** <top risks in 2–3 lines and the controls that matter most>

### Assets & Actors
- Assets: <...>   Actors: <...>

### Trust Boundaries
- TB-1 <A ↔ B> — <what crosses>

### Threats & Risks
| ID | Boundary | STRIDE | Threat | Likelihood | Impact | Basis |
|----|----------|--------|--------|------------|--------|-------|
| T-01 | TB-1 | Spoofing | ... | H | H | ... |

### Controls
| Control | Mitigates | Type (prevent/detect/respond) | Owner skill |
|---------|-----------|-------------------------------|-------------|
| ... | T-01 | prevent | get-it-done / design-the-api |

### Security Requirements
- SEC-01 <checkable requirement> — Addresses: T-01

### Privacy & Data Protection
- <minimization, retention, access, consent>

### Compliance Flags (not legal advice)
- <regime> — Why likely relevant: <...> — Key controls: <...> — Confirm with: legal/compliance

### Residual Risks
- <risk accepted or not fully mitigated, and why>

### Assumptions / Open Questions
- ...

### Not Covered
- <e.g. code-level review, pentest — recommended separately>

### Suggested Next Step
- `lazique-stack:qa-what-if` to attack the design; `show-me-proof` for evidence on SEC requirements
```

If the result is substantial or will be used later, end with a one-line offer to save it as a markdown file (e.g. `security-design-<topic>.md`). Don't write the file unless the user agrees or asked.

**Secrets:** if you find real secrets in provided files (keys, passwords, tokens), don't repeat them — say where they are, masked, and treat it as a High risk to fix.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:secure-the-design`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements, API and data designs; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Decisions:
- Requirements: <SEC ID range>
- Top risks: <T-IDs rated H>
- Constraints:
- Assumptions (unverified):
- Dependencies: <controls each owner skill must implement>
- Open issues:
- Evidence: <inputs reviewed>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **Not enough design detail:** model threats at the level available, mark the report `partial`, and list exactly what detail (data flows, roles, hosting) would sharpen it.
- **User wants to accept a High risk:** record it under Residual Risks as accepted by the user, with the consequence stated plainly.
- **Control conflicts with usability or cost:** offer a proportionate alternative (e.g. step-up MFA only for sensitive actions) rather than dropping the control silently.
