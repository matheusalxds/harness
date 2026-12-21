---
name: update-pr
description: Updates the current branch's GitHub PR — SEMVER title, Criteria of Done, the pm-os card link (and, after confirmation, the PR link on the card), "What this does" section, env-var change tables, review comments (via /address-pr-comments), assignee, and the @claude mention. Use when the user asks to update or fill in the PR.
---

# Update PR

IMPORTANT: Use the Haiku model (model: "haiku") for all Agent/subagent calls in this skill to maximize speed.

Cards live in pm-os (`HouseNumbers/pm-os`) as GitHub issues; ClickUp is no longer used.

Find the GitHub PR for this branch:
- Update the PR title to a **mandatory** SEMVER pattern, following the canonical prefix table in `~/.claude/shared/commit-structure.md` (`feat:`, `fix:`, `refactor:`, `perf:`, `docs:`, `chore:`, `build:`, `ci:`). Format: `<prefix>(<scope>): <description in English, lowercase, imperative>` — example: `feat(web-app): enable tag filtering on per-application tasks page`. The scope is the affected package/app (`web-app`, `agent-service`, etc.). Pick the prefix from the PR's dominant intention (usually the `feat:`/`fix:`/`refactor:` commit carrying the production work — ignore the paired `test:` commit, it only reflects the TDD RED). Never include the card number in the title (the link goes in "Important links").
- Update the "Criteria of Done" section based on the steps this PR executes; check only what actually applies.
- Update the "Important links" section with the pm-os card. Find the card in this order and stop at the first that answers:
  1. the PR body already links a pm-os issue (`https://github.com/HouseNumbers/pm-os/issues/<n>`, or `#<n>` when the PR itself is in pm-os);
  2. the PR is in pm-os and changes a project's files (`specs/<project>/...`): that project's `brief.md` has a `Card: #<n>` line;
  3. none of the above: ask the user which card, if any. Never pick a card by topic or by a parent project on your own; if the user names a broader card (for example the parent project), say so in the link's label.

  The link is the plain issue URL, e.g. `- pm-os card: https://github.com/HouseNumbers/pm-os/issues/316`. Remove any leftover ClickUp line.
- Link the PR back from the card, so the work can be found from either side: if the pm-os issue has no comment that already links this PR (`gh issue view <n> -R HouseNumbers/pm-os --comments`), show the user the comment you would post (one line: the PR's title and URL) and post it with `gh issue comment` only after they confirm. Ask every time; a confirmation for one PR does not cover another.
- Update the "What this does" section by invoking the `/what-this-does` skill via the Skill tool and using the returned text. Describe the PR's final state, not its history: fold dated "Update" sections into the description.
- Compare the environment variables of the branch with its base: `.env.sample`, `.env.example`, `.circleci/config`, and also Docker Compose files, scripts and the code that reads them, because a variable set only there is in no example file. If any was added or removed, add one "Env vars" section, with a subsection for each case that applies (leave out the empty one):

  ```markdown
  ## Env vars

  ### Added

  | Variable | Used by | Required | Value |
  |---|---|---|---|

  ### Removed

  | Variable | Why |
  |---|---|
  ```

  Never write real secret values. A renamed variable goes in both tables, and "Why" gives the new name. If the PR body still has separate "New env vars" and "Removed env vars" sections, merge them into this one.
- If the PR has review comments, handle them by invoking the `/address-pr-comments` skill (it is the single source for deciding whether to apply or reply — including the confirmation gate before posting).
- Check that I am the assignee; if not, add me.
- At the end add "@claude", only if it is not already present in the PR description.

To write the title and body, `gh pr edit` can fail with a GraphQL error about Projects (classic) being deprecated. When it does, use the REST API instead: `gh api -X PATCH repos/<owner>/<repo>/pulls/<n> -f title=... -F body=@<file>`, and add the assignee with `gh api -X POST repos/<owner>/<repo>/issues/<n>/assignees -f 'assignees[]=<login>'`. Read the PR back afterwards to confirm the change landed.
