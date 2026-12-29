---
name: aws-saml-login
description: Gets temporary AWS CLI credentials for the HouseNumbers AWS account (`<AWS_ACCOUNT_ID>`) from the user's Entra/My Apps SAML sign-in, without long-lived keys, and writes the `acq-<role>` profile in ~/.aws on WSL. Also saves the temporary keys the user copied for another AWS account in that account's profile. Use when the user asks to log in to AWS, connect the AWS CLI, refresh or renew AWS credentials, or when an AWS command fails with ExpiredToken / missing credentials. Also use before any task that needs to read ECS, S3, SQS or CloudWatch from this machine.
---

# AWS login (WSL)

Two ways in. Pick by the account or profile the task needs; ask only when neither is clear.

| Account | What the user copies | Script | Profile |
|---|---|---|---|
| HouseNumbers (`<AWS_ACCOUNT_ID>`) | the `SAMLResponse` | `hn-aws-saml.py`, section "HouseNumbers: SAML" | `acq-<role>` |
| Another account whose ready keys can be copied | the three keys | `aws-copied-keys.py`, section "Copied keys" | `<account>_<role>`, with the 12-digit account ID |

## Copied keys

1. Run `aws sts get-caller-identity --profile <profile>`. If it succeeds, say so and stop.
2. If the user has not said the keys are copied, ask them to copy the block with `aws_access_key_id`, `aws_secret_access_key` and `aws_session_token`, and to reply "copiei". Never to paste it in the chat.
3. Run `python3 -I ~/.claude/skills/aws-saml-login/aws-copied-keys.py [profile]`. The profile is needed only when the copied text has no `[profile]` line. The script checks the keys with AWS and the account against the profile's name before it writes, changes only that profile, and blanks the clipboard. It never prints a key.
4. Report the profile and the account. The expiry is not in the copied text: say it is unknown.

The rules at the end apply to both ways.

## HouseNumbers: SAML

The account federates AWS through Entra SAML (My Apps → AWS tile → `signin.aws.amazon.com/saml`). There is no IAM Identity Center, so `aws configure sso` does not work. This skill exchanges the SAML assertion the browser receives for temporary credentials. It is the WSL port of `Connect-HNAwsSaml.ps1` (Windows has no AWS CLI on this machine).

Script: `~/.claude/skills/aws-saml-login/hn-aws-saml.py` — `python3 -I <script> <Role> [profile] [durationSeconds]`
- Roles: `Team` (default), `ViewOnly`, `Admin` (Admin needs an active Andromeda grant at sign-in time).
- Profile defaults to `acq-<role>` (e.g. `acq-team`); duration defaults to 43200 s (12 h, capped by the role).
- It reads the SAMLResponse from the Windows clipboard via `powershell.exe`, calls only `sts:AssumeRoleWithSAML`, writes the profile with `aws configure set`, and blanks the clipboard. It never prints credentials.

### Workflow

1. **Check for a valid session first.** Run `aws sts get-caller-identity --profile acq-team`. If it succeeds, say so and stop — no new login needed.
2. **Check the CLI.** If `aws` is missing, install AWS CLI v2 to the user's home without sudo: download `https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip` into the scratchpad, extract it with Python's `zipfile` (keep file modes; `unzip` is not installed), then `./aws/install -i ~/.local/aws-cli -b ~/.local/bin --update`.
3. **Ask the user to capture the assertion** (reply in pt-BR), exactly these steps:
   1. In **Edge**, open DevTools (F12) → **Network** and tick **Preserve log**.
   2. In **My Apps**, click the AWS tile and sign in.
   3. In Network, select the **POST** request named **`saml`** (to `signin.aws.amazon.com`), open **Payload**, and copy **only the value** of `SAMLResponse`.
   4. Reply "copiei" within ~5 minutes (the assertion expires).
   Tell them never to paste the value into the chat.
4. **When they confirm**, run the script with the requested role (default `Team`).
   - "Clipboard vazio" / "nao tem um SAMLResponse": they copied the wrong thing; repeat step 3.
   - "nao esta no assertion": show the roles they do hold and ask which to use.
   - AssumeRoleWithSAML failure: usually the assertion is older than ~5 minutes or the duration is above the role's maximum; retry with a fresh copy or a smaller duration (e.g. 3600).
5. **Verify** with `aws sts get-caller-identity --profile <profile>` and report the role and the expiry time printed by the script.
6. Use `--profile <profile>` (or `AWS_PROFILE=<profile>`) on every later AWS command.

## Rules

- Never print, log or echo credentials or the assertion; never ask the user to paste them.
- With these credentials, default to read-only calls (describe/list/get, logs, S3 reads into the scratchpad). Ask before anything that changes AWS (uploads, ECS updates, deployments, purges, redrives), every time.
- When the session expires (`ExpiredToken`), run this workflow again instead of working around it.
