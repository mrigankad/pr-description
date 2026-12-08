<p align="center"><img src="assets/logo.png" width="88" alt="pr-description logo"></p>
<h1 align="center">pr-description</h1>
<p align="center">Turns a diff into a PR description: what and why, changes, how to test, risk and rollback.</p>
<p align="center"><a href="https://github.com/mrigankad/pr-description/releases"><img src="https://img.shields.io/github/v/release/mrigankad/pr-description?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="pr-description"></p>
## What it does
Turns a code diff into a pull request description: a title, what and why in two sentences, a changes list, test steps, risk and rollback, a screenshot placeholder for UI work, and the linked issue. Runs a checker for required sections, test steps, title length and imperative wording, and vague phrases. Use when someone says "write the PR description", "PR body for this diff", "describe this change for review", or asks for a pull request text from a branch or commit range.

## How it works
1. **Read the change.** Run the diff against the base branch and read the commit messages. Note the files changed, the tests added or changed, and any config or schema change. See `references/diff-reading.md`.
2. **Find the purpose.** Write down, in plain words, what the change does for a user or a maintainer and what problem it removes. If you cannot, read the linked issue. If there is no issue, ask the author one question before writing.
3. **Write the title.** Imperative, under 72 characters, naming the change. See `references/title-and-wording.md`.
4. **Write what and why.** Exactly two sentences. The first says what changes. The second says why.
5. **List the changes.** One bullet per change a reviewer will see. Group related bullets. Leave out anything that is only formatting.
6. **Write the test steps.** Numbered steps a reviewer can follow, each with an expected result. Include the automated test command if one exists.
7. **Write risk and rollback.** Give a risk level (low, medium or high), the reason, and the exact rollback. Name any data, config or migration step.
8. **Add the screenshot section.** For any UI change, put before and after placeholders. For other changes write "N/A, no UI change".
9. **Link the issue.** Use `Closes #123` or `Refs #123`. If there is none, write "None".
10. **Fill the template and run the check.** Copy `references/pr-template.md`, fill it, save as `pr.md`, then run `python -I scripts/lint_pr.py pr.md`. Fix every FAIL. Decide on each WARN and note why it stays. Run again until there are no FAILs and the score is at least 90.

## Install
```sh
git clone https://github.com/mrigankad/pr-description ~/.claude/skills/pr-description
```
Restart Claude Code, then ask for it by name or run `/pr-description`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/lint_pr.py scripts/examples/pr.bad.md
```

## The rules (17)
| # | Rule |
|---|---|
| 1 | Two sentences for what and why |
| 2 | Imperative title under 72 characters |
| 3 | Name the change, not the ticket |
| 4 | Changes are what a reviewer will see |
| 5 | One purpose per pull request |
| 6 | Test steps a stranger can follow |
| 7 | Every test step has an expected result |
| 8 | Risk has a level and a rollback |
| 9 | Name any migration in the risk section |
| 10 | UI changes need before and after placeholders |
| 11 | Linked issue is always present |
| 12 | Vague words are not descriptions |
| 13 | Say what was left out on purpose |
| 14 | Describe behaviour, not diff mechanics |
| 15 | Do not paste the diff or the logs |
| 16 | Match the repository's language and terms |
| 17 | Keep the check honest |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/diff-reading.md` | diff reading |
| `references/pr-template.md` | pr template |
| `references/title-and-wording.md` | title and wording |
| `scripts/lint_pr.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
