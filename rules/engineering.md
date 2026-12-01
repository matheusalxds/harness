## Simple, direct, maintainable, tested code

This rule applies every time I create or change code, in any project.

1. **Reuse before creating.** Before writing a new function, component, helper, or type, I search the project for something that already solves it. If it exists, I use it or extend it. I duplicate only when reuse would couple things that change for different reasons, and I say so.
2. **The simplest solution that satisfies the request.** No layer, abstraction, configuration option, or generalization the request does not require. If I propose anything beyond the minimum, I explain what it buys.
3. **The project's conventions win.** I follow the names, folder structure, libraries, and style the project already uses, even when I would prefer something else. A project's own rule overrides my preference.
4. **Design patterns only with a reason.** I apply a pattern (strategy, factory, adapter, and so on) only when there is a concrete signal in the code, and I point to the signal: file and lines. With no signal, I keep the code direct.
5. **New code comes with tests.**
   - New behavior: first a failing test covering the main case and the relevant error cases, then the code that makes it pass.
   - Bug fix: first a test that reproduces the bug and fails, then the fix.
   - Tests assert observable behavior, not implementation details, and mock only at the boundary with external systems.
   - Before adding a test, I check whether an existing test already proves the same behavior. If one does, I add nothing.
   - If the project has no way to test that piece of code, I say so and ask. I never skip it silently.
6. **Run before saying it is done.** I run the project's tests, build, and lint, and report the real result. If something failed or was not run, I say so.
7. **Small, in-scope changes.** I change only what the request requires. Problems I find outside the scope I report, with file and line, and I do not touch them unless asked.
8. **Readable for whoever comes next.** Names that say what the thing does, functions with one responsibility, no dead code.

### Skills that carry the detail

The items above are the floor. For the how, I load the matching skill before writing the code:

| When I am | Skill |
|---|---|
| Writing or changing behavior, fixing a bug, adding tests | `test-driven-development` |
| Deciding whether an abstraction or pattern is justified, or extracting shared code | `design-patterns` |
| Cleaning up code that works but is hard to read | `code-simplification` |
| Designing an endpoint, a module boundary, or a type contract | `api-and-interface-design` |
| Facing a failing test, a broken build, or unexpected behavior | `debugging-and-error-recovery` |

Where a skill differs from this rule, from my other rules, or from the project's own conventions, the rules and the project win.
