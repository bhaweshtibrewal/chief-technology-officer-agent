# Worked example: "add SSO by next month"

Everything here is invented. Company A sells a team app. Paths and line numbers are fake.

## Plan

**Goal (owner's words):** "Our biggest trial needs SSO by next month."
**Done means:** a test tenant signs in through an outside identity provider on production, behind a switch.
**Constraints:** four weeks; no change to existing password sign-in.

### What is true today (sources)
- Sessions are issued in one place (`api/auth/session.ts:42`).
- Users have one email-based identity each (`db/schema/users.sql:12`).
- No tenant-level settings table exists (searched `db/schema/`, no match).
- Unknown: whether the trial's provider speaks SAML or OIDC. We will ask the owner.

### Lanes
| Lane | Owner type | Files it writes | Depends on | Gate |
|------|-----------|-----------------|------------|------|
| 1 | platform lead | api/auth/sso/*, migrations/031 | none | rollback proven, security review |
| 2 | frontend lead | app/sign-in/* | 1 | tests, accessibility check |
| 3 | QA lead | tests/e2e/sso.* | 1, 2 | both flows pass on a test tenant |

### Gates, in order
1. Migration 031 applied on a branch database with rollback proven. Evidence: the apply sheet output.
2. Security review of lane 1 with no Blocker open. Evidence: the review note.
3. End-to-end sign-in on production for the test tenant, switch on for that tenant only. Evidence: the smoke run.

### Tech-debt and risk register (new rows)
| Item | Impact | Cost now | Cost later | Owner | Review |
|------|--------|----------|------------|-------|--------|
| Users keyed by email only | Breaks when a person changes email at their provider | 3 days | grows with every tenant | platform lead | week 3 |

## Decision record

**Decision:** build SSO on an open-source library or buy a hosted identity service.

| | Open-source library | Hosted service |
|-|---------------------|----------------|
| Cost to build | 8 days | 3 days |
| Cost to run | our servers | per active user fee |
| Cost to reverse | low, our code | medium, user records live with them |
| Licence and duties | permissive, keep the notice | commercial terms |
| Exit door | swap the library behind one adapter | export users, then rebuild |
| Cost to run at 10x | flat | ten times the fee |

**Recommendation:** the open-source library behind one adapter module. It is cheaper to reverse and flat at 10x.
Change our mind if the build runs past 12 days.

## Waiting on the owner

1. SAML or OIDC first? (a) OIDC (b) SAML. Recommend (b) as a guess until the owner has asked: company providers often speak SAML.
   Default if no answer by Friday: (b).
2. Switch on for the trial tenant on kickoff day or the day before? (a) day before (b) kickoff day. Recommend (a): one
   day of slack. Default: (a).
