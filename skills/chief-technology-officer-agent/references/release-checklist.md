# Release go or no-go

Every line needs evidence (a command output, a test run, a link to a proof). Any red line means no-go.

## Build
- [ ] Tests, type check, build and lint are green on the release commit.
- [ ] The release commit is the one that will deploy. No unreviewed commits on top.

## Review
- [ ] Security, money, migration and data changes had an independent review.
- [ ] No Blocker open. Any open Major has the owner's written yes.

## Data
- [ ] Migrations needed by this release are applied in the right order, or the code tolerates them missing.
- [ ] Rollback for each migration is written and proven.

## Runtime
- [ ] Background workers deploy the same commit as the web app.
- [ ] Shared switches hold matching values in every runtime.
- [ ] Required environment names are present and non-empty (names only, never values).

## Proof
- [ ] A smoke test on production after deploy is written and ready to run.
- [ ] Monitoring and alerts cover the new paths.

## Way back
- [ ] A rollback plan with the exact steps and who runs them.

**Verdict:** go | no-go. If no-go: reasons, and the shortest path to go.

## Switch register

| Switch | Where it lives | Current | Safe value | Who flips | What breaks if wrong |
|--------|---------------|---------|------------|-----------|----------------------|

Check every switch that two runtimes read holds the same value in both.

## Truth sweep

Run it when a model, a lead or a month changes. Also run it before any status report to investors or customers.

1. List every item marked done or live.
2. For each, find the code path and a proof from the last 30 days.
3. Mark it with one label: proven live, proven in code only or claimed without evidence.
4. Downgrade anything without evidence. Report the count of each.
