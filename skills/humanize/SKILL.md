---
name: humanize
description: "Write or rewrite a message in Matheus's own voice: first person, friendly, in English, and not reading as AI-generated. Use when the user asks to humanize a text, make it friendlier or more natural, write it 'do meu jeito', or says /humanize. Works for any message (Teams, email, a question to a team); for PR review requests use /teams-msg instead. Optional argument: word limit. Example: `/humanize`, `/humanize 120`."
---

# Humanize

Turns a draft, a list of points or a goal into a message Matheus can paste as his own. It only produces text: it never sends or posts anything.

## Before writing

1. Read `~/.claude/shared/human-voice.md` and follow it. It is the source for tone, AI tells, emojis and Teams formatting.
2. Find the input: the text or points the user gave in this turn, or else the last message drafted in the conversation. If neither is clear, ask which text to work on.

## Rules

- **Write in English**, even when the input is in Portuguese.
- **Keep the substance.** Facts, names, numbers, dates, links, code identifiers and quoted words stay exactly as given. Never add a fact, a promise or a deadline that is not in the input; if the message needs one, ask.
- **Keep the asks.** Every question or request in the input stays in the output, in the same order, with the same meaning. Closed questions stay closed.
- **Match the audience.** A message to a lead or another team is warm but brief; to close teammates it can be more casual.
- **Word limit:** $ARGUMENTS words if given. Otherwise keep it no longer than the input, and shorter when you can.
- **Sensitive data:** no borrower NPI, secrets or credentials in the text. Mask identifiers to the last 4. If the input has any, point it out.

## When the message asks a team something

Use the format already in use for these messages (`my-personal-docs/lo-portal-ai/agent-factory/answers-draft.md`, "Como estamos escrevendo as mensagens"):
- short context;
- what we already know, framed as assumptions to check ("From what I've seen…", "please correct anything that's off");
- numbered, closed questions, using the words of whoever asked for the answers;
- one topic per message.

## Output

- The final text, ready to paste, in a quote block.
- Below it, in Portuguese and only if there is something worth saying: what changed in meaning, and anything you could not keep.
