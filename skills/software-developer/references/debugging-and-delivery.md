# Debugging, performance, delivery

## Debugging method

1. **Reproduce it.** Find the smallest reliable set of steps. If you cannot reproduce it, gather more facts (exact error, logs, version, environment, what changed recently) before guessing.
2. **Read the evidence.** The complete error message and stack trace, top to bottom. The logs around the time. Most answers are in text that was skimmed.
3. **Locate.** Narrow down where it goes wrong:
   - Follow the data: where is the value last correct, where is it first wrong?
   - Halve the search: disable or bypass half the path and see which half holds the fault.
   - Find what changed: if it used to work, compare versions; `git bisect` finds the commit.
4. **Hypothesise.** State one specific, testable cause: "The list is empty because the filter runs before the data loads."
5. **Test the hypothesis** with the cheapest experiment: a log line, a debugger breakpoint, a small test, a direct call. One change at a time.
6. **Fix the cause,** not the place where the symptom appears. Ask why the cause was possible.
7. **Prove it.** Write a test that fails without the fix. Run the original reproduction. Run the surrounding tests.
8. **Look for siblings.** Is the same mistake made elsewhere?
9. **Clean up** the debugging output and record what was learned.

Habits that waste time: changing several things at once; assuming a part "cannot be the problem" without checking; fixing by adding a special case; retrying until it passes; trusting that the code running is the code you are reading (check the build, the cache, the deployed version, the branch).

When stuck: explain the problem aloud or in writing step by step; check the assumptions one by one; reduce to a minimal example; read the documentation or the library's source; take a break; ask, with what you have tried.

### Common culprits by symptom

| Symptom | Check first |
|---|---|
| Works locally, fails elsewhere | Environment variables, versions, file paths and case sensitivity, time zone, missing migration, data differences |
| Fails intermittently | Race condition, shared state between tests, time or date dependence, network, caching, resource limits |
| Wrong result, no error | Swallowed exception, default value hiding a failure, off-by-one, type coercion, stale cache |
| Suddenly slow | A query without an index, a query inside a loop, data grew, a retry storm, memory pressure |
| Fails after an upgrade | Changelog and migration guide for breaking changes, transitive dependency changed |
| Build fails | The first error, not the last; clean build; lock file out of sync; tool version |

## Performance

1. **Measure first.** Define the number (response time at a percentile, throughput, memory) and the target. Get a baseline under realistic data and load.
2. **Profile** to find where the time or memory actually goes. Intuition is usually wrong about this.
3. **Fix the largest cost first:** usually the amount of work (unnecessary queries, repeated computation, loading more than needed) before the speed of the work.
   - Database: queries in loops, missing indexes, fetching whole rows or tables, no pagination.
   - Network: too many round trips, no batching, payloads larger than needed.
   - Algorithm: quadratic behaviour on data that grew.
   - Caching: only after the above, with a clear rule for when entries expire.
4. **Measure again** with the same method. Keep the change only if it helped.
5. Do not trade readability for speed where speed does not matter.

## Pull requests

Keep them small: one purpose, reviewable in one sitting. Split a large piece of work into a sequence (preparatory refactor, then the feature, then clean-up).

```text
TITLE      Imperative, specific: "Add rate limiting to login endpoint"

WHAT       What this change does, in two or three sentences.
WHY        The problem or requirement. Link to the task.
HOW        The approach and any decision a reviewer might question.
TESTING    What was run and the result. How a reviewer can check it by hand.
RISK       What could break, and how to roll back.
NOTES      Out of scope, follow-ups, screenshots for interface changes.
```

Before asking for review: read your own diff, make sure checks pass, and remove anything unrelated. Follow the repository's pull request template when there is one.

## Releasing

- Know the steps before the day: build, tests, migration, deploy, verify, roll back.
- Separate deploying code from switching a feature on where possible (feature flags, gradual rollout).
- Database changes: backwards compatible with the code version before and after, tested on a copy of realistic data, with a backup and a way back. Destructive steps come last and separately.
- After release: check the logs, the error rate, and the key user path yourself. Keep watching for the period in which problems usually show.
- Record what was released and when.

Release checklist:

- [ ] All checks pass on the exact version being released.
- [ ] Changes since the last release are listed.
- [ ] Migrations rehearsed; backup taken.
- [ ] Configuration and secrets in place for the target environment.
- [ ] Rollback steps written and tried.
- [ ] Someone is watching after release, and knows the signals.
- [ ] The human owner approved the release.

## When production breaks

1. **Restore service first.** Roll back or switch off the change. Find the root cause afterwards.
2. **Tell people** affected what is happening and when the next update comes.
3. **Keep a timeline** of what was seen and done.
4. **Afterwards, a review without blame:** what happened, why it was possible, how it was detected, what would have caught it earlier, and specific actions with owners.

## Estimating work

- Break the task down until the pieces are familiar.
- Give a range and say what the range depends on.
- Include reading the code, tests, review, fixing what review finds, and release.
- Say what you have not looked at yet. Re-estimate when you learn more, and say so early.

## Reporting finished work

```text
DONE        What was implemented, in plain words. Link to the change.
VERIFIED    Commands run and results (tests: n passed, n failed; linter; manual checks).
NOT VERIFIED  What could not be run or checked here, and how to check it.
CHANGED     Files or areas touched. Anything the reader would not expect.
RISKS       What might be affected. How to roll back.
FOLLOW-UPS  What is left, what was deliberately not done, suggested next steps.
```

If tests fail, say so with the output. If a step was skipped, say that. A precise "three of forty tests fail, here is why" is more useful than a confident "done".

## Explaining code to a non-developer

State what it does for the user first, then how in everyday terms, then the consequences (cost, risk, time). Avoid jargon or define it once. Offer the decision they need to make, with a recommendation.
