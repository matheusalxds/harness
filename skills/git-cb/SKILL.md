---
name: git-cb
description: Creates a new branch named after a pm-os card (type/<issue-number>-<short-description>). Use when the user asks to create a branch for a card or starts work on a card.
argument-hint: <pm-os-issue-number-or-url>
disable-model-invocation: true
---

# Create Branch from a pm-os Card

Cards live in pm-os (`HouseNumbers/pm-os`) as GitHub issues; ClickUp is no longer used.

Create a new branch based on the card:

- Use $ARGUMENTS as the issue number (`<n>`, `#<n>` or `https://github.com/HouseNumbers/pm-os/issues/<n>`)
- Read the card to get context (title, body):
  ```bash
  gh issue view <n> -R HouseNumbers/pm-os --json number,title,body
  ```
- Follow conventional-commit type prefixes for branch naming:
  - feat/ for new features
  - fix/ for bug fixes
  - chore/ for maintenance tasks
  - refactor/ for code refactoring
- Use a very short, clear branch name
- Branch format: <type>/<issue-number>-<short-description>
  - Example: feat/316-date-table
  - The number lets `/create-plan` (`.plans/<issue-number>-<slug>.md`) and `/deep-review` find the plan for the branch
- Create the branch with:
git cb <branch-name>
- Inform the user:
  - The branch name created
  - Next steps to start development
