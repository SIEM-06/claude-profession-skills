# Engineering practices

## Design

- **Start from the interface.** Decide how the code will be called (function signature, endpoint, command, data shape) before how it works inside. Write an example of its use.
- **Simplest thing that meets the requirement.** Add generality when the second or third real case appears, not before.
- **One reason to change.** A module or function does one job. If its description needs "and", consider splitting.
- **Make wrong states hard to represent.** Use types, constraints, and validation at the boundary so the inside can trust its data.
- **Keep side effects at the edges.** Logic that only computes is easy to test; logic mixed with network and disk is not.
- **Depend on what is stable.** Wrap external services and volatile libraries behind a small interface of your own.
- **Data outlives code.** Take extra care with schemas, formats, and public interfaces. Changing them later is expensive. Make changes backwards compatible, or migrate in steps: add the new, move the readers and writers, remove the old.
- For a significant choice, write a short decision note: context, options considered, decision, consequences.

Choosing between a library, a service, and writing it yourself: prefer what the project already uses; then the platform's standard library; then a well-maintained dependency; write your own only for what is core or trivial.

## Readability

- Names say what a thing is or does, at the level of detail its scope needs.
- Functions are short enough to hold in the head and do what their name says, nothing more.
- Return early instead of nesting deeply.
- No magic numbers or strings: name them.
- Comments explain why, constraints, and non-obvious consequences. Delete comments that restate the code.
- Follow the project's formatter and linter. Do not argue with them in a feature change.
- Remove dead code. Version control remembers it.

## Testing

What to test:

- The behaviour the change promises, through the public interface.
- Edge cases: empty, one, many; zero and negative; limits; missing and malformed input; duplicates; unicode; time zones and dates; concurrency where relevant.
- Failure paths: the dependency is down, the file is missing, the permission is denied.
- Every bug fixed gets a test that fails before the fix.

How:

- Many fast tests of small units of logic, fewer tests that join components (database, API), a few that drive the whole system as a user would.
- A test states its setup, the action, and the expected result plainly. One behaviour per test. The name says what is being checked.
- Tests must be able to fail. Confirm a new test fails when the code is wrong.
- Tests are deterministic: control time, randomness, and the network. A test that sometimes fails gets fixed or removed, not retried.
- Replace external systems with fakes at the boundary, but do not mock so much that the test only checks the mocks.
- Keep tests as readable as production code.

Writing the test first is useful when the expected behaviour is clear: it pins down the interface and proves the test can fail.

Coverage numbers show what is not tested. They do not show that what is covered is tested well.

## Security basics

- **Never trust input.** Validate type, length, range, and format on the server side. Encode output for its context.
- **Injection:** parameterised queries for databases; no string-built shell commands, queries, or HTML with user data.
- **Authentication and sessions:** use the framework's or a well-established library's mechanisms. Do not write your own cryptography or password storage.
- **Authorisation:** check on every request that this user may do this action on this object. Most serious web flaws are missing checks.
- **Secrets:** from environment or a secrets manager. Never in the repository, logs, error messages, or client code. If one leaks, rotate it; deleting the commit is not enough.
- **Least privilege:** each component, token, and database user gets only what it needs.
- **Dependencies:** pin versions with a lock file, check for known vulnerabilities with the ecosystem's audit tool, update regularly, be suspicious of new or obscure packages and of names that are near-misses of popular ones.
- **Data protection:** collect the minimum personal data, encrypt in transit and at rest where appropriate, do not log personal data or tokens.
- **Errors:** detailed in logs, generic to the user.
- Use the current OWASP Top 10 as a review checklist for web applications; look it up instead of reciting it.

AI-generated code needs the same review as any other code, and a little more: check that every function and package it uses exists, that it handles errors, and that it did not introduce an unsafe default.

## Dependencies and versions

- Check what the project already has before adding anything.
- Read the current documentation for the installed version. APIs change between major versions, and memory of an older version is a common source of bugs.
- Before adding a package: is it maintained, widely used, compatibly licensed, and reasonably small? What does it pull in?
- Upgrade in small steps, read the changelog and migration notes, run the tests after each step.

## Version control

- Work on a branch unless the project works differently.
- Commit small, coherent steps. Each commit builds and passes tests where practical.
- Commit message: a short summary line in the imperative ("Add retry to payment client"), a blank line, then why the change was made and anything a future reader needs. Follow the repository's convention if it has one.
- Do not mix formatting changes with behaviour changes.
- Review `git diff` before every commit. Check that no secrets, build output, or unrelated files are included.
- Pull and integrate often to keep conflicts small.
- Do not rewrite history that others have pulled. Never force-push a shared branch without agreement.

## Code review

Order of attention, following Google's published guidance on what to look for:

1. **Design:** does the change belong here and fit the system?
2. **Functionality:** does it do what was intended, including edge cases and concurrency? Is that good for users?
3. **Complexity:** could it be simpler? Is anything built for a future that may not come?
4. **Tests:** present, correct, able to fail, maintainable?
5. **Naming and comments:** clear, necessary, explaining why?
6. **Style and consistency:** follows the guide and the surrounding code?
7. **Documentation:** updated where behaviour, build, or usage changed?

Also: read every line; look at the whole file, not only the changed lines; get a specialist's eye for security, privacy, concurrency, accessibility, or internationalisation where relevant.

How to comment:

- Be specific and explain the reason. Suggest a concrete alternative.
- Separate what must change from preferences. Prefix optional points ("Nit:").
- Comment on the code, not the author. Ask questions where you may be missing context.
- Mention what is done well.
- Approve when the change improves the overall health of the code, even if you would have written it differently. Do not hold a change for perfection, and do not approve one that makes the codebase worse.
- Review promptly. Slow review is a cost to the whole team.

When receiving review: assume good intent, answer every comment, fix or explain, and do not take it personally. If a reviewer misunderstood, the code probably needs to be clearer.

Review output format:

```text
VERDICT     Approve / Approve with small changes / Changes needed
SUMMARY     Two or three sentences on what the change does and the overall view.
MUST FIX    Numbered, each with file and line, the problem, and a suggested fix.
SHOULD FIX  Numbered.
OPTIONAL    Nits and ideas.
GOOD        What was done well.
NOT REVIEWED  Anything you did not or could not check.
```
