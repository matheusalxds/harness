---
name: design-patterns
description: Decides whether a design pattern is justified and which one, starting from a concrete signal in the code. Use when creating or restructuring code that has branching by type, several interchangeable implementations, an external dependency to isolate, object construction with many options, or duplicated logic that might be extracted. Use when the user asks to apply, review, or remove a pattern (strategy, factory, adapter, facade, decorator, observer, repository, builder, state, command, dependency injection), or asks whether an abstraction is worth it.
---

# Design Patterns

A pattern is a cost: one more indirection to read, name, and test. It pays for itself only when the code already shows the problem the pattern solves. The default answer is direct code.

## Decision procedure

Follow these steps in order. Stop at the first one that settles the question.

1. **Name the signal.** Point to the file and lines that show the problem. No signal in the code, no pattern.
2. **Try the direct fix first.** A function, a lookup object, a guard clause, or a parameter often removes the signal. If it does, use it.
3. **Check what the project already does.** If the project solves the same problem somewhere with a given structure, use that structure, even when another pattern looks better.
4. **Pick the smallest pattern that removes the signal.** Use the table below.
5. **State the trade.** Say what the pattern buys and what it costs (files added, indirection, test surface).
6. **Keep behavior covered.** Restructuring existing code needs tests that pass before and after, unchanged.

## Signal to pattern

| Signal in the code | Try first | Pattern when the direct fix is not enough | Do not use when |
|---|---|---|---|
| The same `if`/`switch` on a type or mode appears in two or more places | Lookup object keyed by the type | **Strategy**: one implementation per variant behind one interface | There is one branch point, or two variants that will not grow |
| Callers build objects with `new` plus setup logic repeated across files | One plain creation function | **Factory**: creation chosen by input, hidden behind one function | There is a single concrete type |
| Code depends directly on the shape of a third-party SDK or external API | Thin wrapper function at the call site | **Adapter**: your interface in front, their shape behind | The dependency is used in one place and is stable |
| Callers must call several subsystems in a fixed order | One function that does the sequence | **Facade**: one entry point over the subsystems | Callers need the individual steps separately |
| Cross-cutting behavior (logging, caching, retry, auth) copied around the same calls | Higher-order function or middleware the framework already offers | **Decorator**: wrap the same interface, add the behavior | The behavior applies to one call |
| One module must react to another without the source knowing who listens | Direct function call | **Observer / events**: publish and subscribe | There is one listener and the coupling is acceptable; events hide control flow |
| Queries and persistence details spread through business logic | Functions grouped in one data module | **Repository**: collection-like interface over storage | The ORM or data layer in use already is that interface |
| A constructor or function takes many optional arguments or boolean flags | Options object with defaults | **Builder**: stepwise construction with validation at the end | An options object is enough |
| Behavior depends on a status field, with transitions checked in many places | Transition table (`from` and `event` to `to`) | **State machine**: explicit states and allowed transitions | There are two states and one transition |
| Actions must be queued, retried, undone, or logged as data | Plain function plus arguments | **Command**: the action as an object or message | The action runs once, immediately |
| A unit creates its own collaborators, so tests cannot replace them | Pass the collaborator as a parameter | **Dependency injection**: collaborators supplied from outside | A container would be added only for this; pass parameters instead |
| The same algorithm skeleton repeats with one or two differing steps | Function that takes the differing step as a callback | **Template method** | Inheritance would be introduced only for this; prefer the callback |
| Callers repeat `null` checks for an absent collaborator | Default value at the boundary | **Null object**: an implementation that does nothing | Absence is an error that must surface |

## Extraction and reuse

- **Extract on the third occurrence**, not the second. Two similar blocks may still diverge.
- **Same shape is not same meaning.** Extract only code that changes for the same reason. Two validations that look alike but belong to different business rules stay separate.
- **Extract into where the project keeps shared code.** Do not create a new `utils` or `common` location when one exists.
- **Composition before inheritance.** Reach for inheritance only when the project's framework requires it.
- **Depend on the narrowest interface.** A function that needs one field takes that field, not the whole object.

## Over-engineering signals

Remove or refuse the pattern when any of these is true:

- An interface with exactly one implementation and no test double that needs it.
- A factory that returns a single type.
- A strategy with one strategy.
- A wrapper that forwards every call unchanged.
- A layer whose functions only call the layer below with the same arguments.
- A configuration option that no caller sets.
- A generic type parameter instantiated with one type.
- A singleton used to share mutable state. Pass the dependency instead.
- An event used where the publisher awaits the single listener's result.

## Testing the result

- Each variant (strategy, state, command handler) gets its own unit tests for its rules.
- The selection logic (factory, lookup, transition table) is tested once, including the unknown-input case.
- Adapters are tested against the contract they translate: given their input shape, the output shape you promise.
- Facades and decorators are tested for what they add, not for what the wrapped code already proves.

## How to report

When proposing or applying a pattern, state:

1. **Signal**: file and lines.
2. **Direct fix considered**: what it was and why it was not enough.
3. **Pattern chosen**: name and the files it adds or changes.
4. **Cost**: the indirection added.
5. **Tests**: which tests cover the behavior before and after.

When the answer is "no pattern", say that and name the direct fix.
