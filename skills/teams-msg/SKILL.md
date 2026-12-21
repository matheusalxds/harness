---
name: teams-msg
description: "Generate a Teams message requesting review for the current branch's PR. Writes in first person, friendly human tone, with PR + pm-os card links. Optional argument: word limit (default 200). Example usage: `/teams-msg` for the default limit, `/teams-msg 100` to cap the message at 100 words."
---

Use the Haiku model (model: "haiku") for all Task/subagent calls in this skill to maximize speed.

This skill only generates the Teams message and never posts or sends it anywhere. Output the final message text directly in the conversation for the user to copy and paste manually.

Before generating the message, check if the GitHub PR for the current branch is in Draft mode. If it is, use `gh pr ready` to mark it as Ready for Review first, then proceed with generating the message.

Cards live in pm-os (`HouseNumbers/pm-os`) as GitHub issues; ClickUp is no longer used. Before generating the message, find the PR's card, in this order, stopping at the first that answers:
1. the PR body links a pm-os issue (`https://github.com/HouseNumbers/pm-os/issues/<n>`, or `#<n>` when the PR itself is in pm-os);
2. the PR is in pm-os and changes a project's files (`specs/<project>/...`): that project's `brief.md` has a `Card: #<n>` line;
3. none of the above: ask the user which card, if any. Never pick a card by topic on your own. With no card, the message goes out without a `Card:` line.

Then make sure the card links back to the PR, the step people most often forget: if the issue has no comment that already links this PR (`gh issue view <n> -R HouseNumbers/pm-os --comments`), show the user the one-line comment you would post (`PR: <title> — <url>`) and post it with `gh issue comment` only after they confirm. Ask every time. If a comment already links the PR, skip this silently. Only after this check, proceed to generate the Teams message.

---

## Voice & humanization (the most important rule)

**Write as the actual author of the PR talking to teammates on Teams.** Always in first person. Always as a human. The message should read like something a real developer typed casually, not like an AI writing a summary.

Read `~/.claude/shared/human-voice.md` first and follow it: first person, human tone, AI tells, emojis, Teams formatting and the "Tuesday afternoon" test live there. The rules below are the ones specific to a PR review message.

### Message structure (opener)
- **Always start with a short cheer greeting** followed by a blank line before the main text. Prefer a warm wave: `Hey team! 👋`, `Morning team! 👋`, `Folks! 👋`. Other friendly alternatives: `Hey team! 🎯`, `Morning! 🚀`, `Folks! ⚡` — but `👋` should be the default when no specific emoji fits the change.
- The cheer line is standalone — never continue the same line into the explanation. Blank line right after.

### Message structure (closing)
- **End with a warm, human closing**, not a transactional one. `Review whenever, thanks!` is acceptable but usually too dry — prefer something that acknowledges the reviewer's time.
- Good closings (pick based on tone fit):
  - `Appreciate any eyes on it when you have a moment, thanks a bunch! 🙏`
  - `Whenever you get a breather, a review would be super helpful. Thanks! 🙏`
  - `Happy to walk through anything unclear, thanks for the look! 🙏`
  - `Grateful for a set of eyes whenever you have a sec 🙏`
- Avoid stiff / robotic CTAs like `Please review at your earliest convenience` or `Kindly review when possible`.
- Still avoid over-the-top gushing (`Thanks sooo much!!`, `You're amazing!`) — warmth ≠ flattery.

---

## Message guidelines

- Write in English.
- Explain clearly what the change does and — even more important — *why* it exists (the motivation).
- Add a bit of context or detail the reader would need to understand the change without opening the PR.
- **Frame the message around the engineering problem this PR fixes and what the code does to fix it.** Do NOT mention review-process meta — e.g. "I addressed Gemini review feedback", "shipped the review fixes", "resolved N inline comments", "follow-up on the X PR after Gemini caught...". Even when this is the *second* Teams message on the same PR after additional commits, write it as a fresh problem-then-fix pitch. The audience cares about the engineering substance, not the review iteration or reviewer identity (Gemini bot, Claude bot, etc.).
- Use backticks (`` ` ``) to highlight important fields, file names, technical keywords.
- End with a warm closing that asks for review without sounding transactional — see "Message structure (closing)" above for examples.
- Max $ARGUMENTS words (default: 200 if no argument provided). Shorter is usually better.
- Emojis follow the shared file; here usually one in the cheer and optionally one at the sign-off.
- Add the PR link (prefix `PR:`).
- Add the pm-os card link on the next line (prefix `Card:`), as the plain issue URL. Leave the line out when the PR has no card.
- If you find multiple repos using the same context, ask the user if they prefer to separate in multiple messages or a single message.
- If the PR is in Draft mode, run `gh pr ready` first.

---

## Example — good vs bad

❌ **Bad (sounds AI-generated):**
> Hey team! 🎯 Super excited to share this refinement on the `R9` workflow that drafts outreach emails after a Conditional Approval. 🧩 This PR introduces two key prompt-level changes that enhance the borrower experience. 🚀
>
> • The agent no longer proactively flags large deposits.
> • LOE requests are now in question format.
>
> This was implemented following strict TDD with comprehensive eval coverage. ✅ Would love your review when you have a chance! 🙏🎉

Why it's bad: cheer runs into the same line as the pitch, "Super excited", third-person ("This PR introduces"), marketing words ("enhance", "comprehensive"), emoji stacking, double sign-off.

✅ **Good (sounds human):**
> Hey team! 👋
>
> Quick one on `R9`: after the demo the processors pointed out the `borrower` email was doing two things they wanted to change, so I shipped the prompt tweak.
>
> • I stopped flagging large deposits upfront (they'll be handled reactively once the statement is in).
> • I changed `LOE` requests to a plain-language question instead of "write a letter".
>
> Branch 1 of 4 on this card, `LO`, `Title`, and `HOI` follow-ups next.
>
> PR: https://github.com/…
> Card: https://github.com/HouseNumbers/pm-os/issues/…
>
> Appreciate any eyes on it when you have a moment, thanks a bunch! 🙏

Why it's good:
- Cheer on its own line with a friendly `👋`, blank line separating it from the pitch.
- Explains *why* in the same breath as *what* ("after the demo the processors pointed out…").
- First person throughout (`I stopped`, `I changed`, `I shipped`).
- Parenthetical side-notes sound conversational ("they'll be handled reactively once the statement is in").
- One emoji in the cheer, one at the sign-off — nothing in between.
- Warm closing that acknowledges the reviewer's time without being gushy or robotic.
