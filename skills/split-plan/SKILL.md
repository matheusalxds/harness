---
name: split-plan
description: Splits an implementation plan into individually shippable feature files — creates a subfolder with one Markdown file per feature plus an overview mapping dependencies, so features can be implemented sequentially or in parallel, and a new session can resume from the overview alone. Files stay local. Use when the user asks to split, break down, or parallelize a plan, or to resume work from a split plan.
argument-hint: <plan-file-path>
---

# Split Plan into Features

Input: the plan file passed in $ARGUMENTS; if absent, use the most recent file in `.plans/` (where `/create-plan` persists validated plans); then the plan most recently produced in this conversation; if none exists, ask which plan to split.

## Steps

1. Read the full plan and identify independently shippable features — vertical slices that each deliver working behavior, not horizontal layers ("all schemas", "all tests").
2. Create a subfolder named after the plan, next to the source plan file (default `.plans/<plan-slug>/`, which `/create-plan` already keeps git-ignored; if the plan only exists in conversation, confirm the destination with the user).
3. Write one file per feature, named `NN-<feature-slug>.md`, containing:
   - **Goal** — what this feature delivers on its own
   - **Scope** — files touched and planned commits (keep the source plan's commit typing)
   - **Tests** — scenarios this feature must cover
   - **Reuse**: existing code this feature must use, with paths, taken from the source plan's "Existing code reused"
   - **Boundaries**: files and areas this feature must not touch, including the source plan's Out of scope items adjacent to it
   - **Depends on** — explicit feature numbers (e.g. `depends on: 02`), or `none`
   - **Verification** — the concrete verification commands from the source plan that exercise this feature (filter the plan's verification section to this feature's scope; if none apply, state an objective way to verify)
   - **Done when** — objective completion criteria, citing the source plan's acceptance criteria (`AC-n`) this feature satisfies
4. Write `00-overview.md` with: the source plan's Context and Out of scope, the ordered feature list, which features are sequential vs parallelizable (derived from the dependency declarations), a suggested implementation order, a Progress table (one row per feature: status `pending` / `done`, evidence), and a **Handoff** section with:
   - **Branch**: the branch the work happens on, or `not created yet`
   - **Next step**: the feature number and the exact step inside it to do next
   - **Decisions**: choices made during implementation that the plan does not record, each with its reason
   - **Open questions**: what is blocked or waiting on someone, or `none`
   - **Resume prompt**: the line to paste in a new session: `Continue the work in .plans/<plan-slug>/00-overview.md`
5. Report the folder path, a one-paragraph parallelization summary, and the resume prompt.

## Resuming in a new session

When a session starts from the resume prompt:

1. Read `00-overview.md` (Progress and Handoff) and the source plan's Context.
2. Check Progress against `git log` on the branch. A row marked `done` without recorded evidence goes back to `pending`.
3. Open only the feature file named in **Next step**, plus the feature files it depends on, and continue from there.

Keep the Handoff section current: update it after each feature moves to `done`, after any decision the plan does not record, and before the session ends. Anything a new session would need to ask about goes there, not only in the conversation.

## Rules

- Each feature file must be executable in isolation by someone holding only that file plus the overview.
- Dependencies are always explicit by feature number — never implied by ordering.
- Features are parallelizable only when their Scope file sets are disjoint. A shared file (schema, barrel `index.ts`, `package.json`, shared config) makes them sequential, with an explicit dependency.
- A feature moves to `done` in the overview's Progress table only after its Verification commands pass, with the command and the date recorded as evidence.
- The split stays in local files. Never create issues, cards, or other tracker items from it.
- When the last feature moves to `done`, run the final check of `/create-plan` (step 12, the review agents in audit mode on the branch's diff) before the work is declared done.
- Split and reorganize the source plan's content — do not rewrite or invent; if the plan lacks information a feature file needs, flag the gap in that file instead of filling it in.
