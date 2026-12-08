---
name: pr-description
description: |
  Turns a code diff into a pull request description: a title, what and why in two sentences, a changes list, test steps, risk and rollback, a screenshot placeholder for UI work, and the linked issue.
  Runs a checker for required sections, test steps, title length and imperative wording, and vague phrases.
  Use when someone says "write the PR description", "PR body for this diff", "describe this change for review", or asks for a pull request text from a branch or commit range.
metadata:
  version: "1.0.0"
---

# Pull request description

## Why it exists
A reviewer decides in the first minute whether a pull request is worth their time, and a description that says "fixed stuff" makes them open every file. A description that states the change, shows how to check it, and says how to undo it lets the reviewer start in the right place and lets whoever deploys it know the risk.

Three things make the description do its job:
- **The why is visible.** The diff shows what changed. Only the description says why.
- **The test steps are followable.** A reviewer who has never seen the code can run them and know the result is right.
- **The risk has a rollback.** A change that cannot be undone quickly is marked as such before it is merged.

## Working rules
- The description is written from the diff, the commit messages and the linked issue. The diff alone does not say why.
- Read the full diff before writing the first line. Changes in one file can serve a purpose stated in another.
- The title and the what-and-why paragraph come last in the writing order, because they depend on the rest.
- Say what the reviewer will see. Do not narrate the diff line by line.
- Keep the description in the language the repository uses for its other pull requests.
- Footers, sign-offs and attribution lines are not part of this skill. Add them only where the user's own rules ask for them.

## How to work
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

## Output spec
A markdown file with these parts, in this order:
- `Title:` on the first line, as plain text.
- `## What and why`: two sentences.
- `## Changes`: a bullet list.
- `## How to test`: numbered steps, each with its expected result.
- `## Risk and rollback`: a risk level, a reason and a rollback step.
- `## Screenshots`: placeholders for UI changes, or "N/A".
- `## Linked issue`: the issue reference, or "None".

The checker reads the file, so keep the headings exactly as written above.

## 1. Two sentences for what and why
Before: "This PR changes the export code and adds some tests and also cleans up the writer, which was messy."
After: "Empty sheets exported without their header row, so the file could not be imported. The writer now writes the header before it checks for rows."

## 2. Imperative title under 72 characters
Before: "Fixed the export bug where the header was missing from empty sheets in the CSV output file."
After: "Keep header row when exporting empty sheets"

## 3. Name the change, not the ticket
Before: "PROJ-1182"
After: "Keep header row when exporting empty sheets" with "Closes PROJ-1182" in the linked issue section.

## 4. Changes are what a reviewer will see
Before: "Updated writer.py, export.test.ts and the README."
After:
- Write the header row before the empty-sheet check in the CSV writer
- Add a test for an empty sheet with headers

## 5. One purpose per pull request
Before: A header fix, a dependency upgrade and a colour change in one pull request, with one description.
After: Split the work, or name each purpose in the what-and-why and list the changes under each. A reviewer should never have to guess which change serves which purpose.

## 6. Test steps a stranger can follow
Before: "Test the export."
After:
1. Create a sheet with three headers and no rows.
2. Export it as CSV.
3. Expected: the file has one line with the three headers.

## 7. Every test step has an expected result
Before: "1. Open the page. 2. Click export."
After: "2. Click export. Expected: the download starts within 2 seconds and the file opens with the header row."

## 8. Risk has a level and a rollback
Before: "Risk: low."
After: "Risk: low. Only the CSV writer changes, and no stored data is affected. Rollback: revert this commit and redeploy."

## 9. Name any migration in the risk section
Before: The pull request renames a config key and the risk section does not mention it.
After: "Risk: medium. The `timeout` key is renamed to `timeout_ms`. Existing configs must be updated before deploy. Rollback: revert and restore the old key."

## 10. UI changes need before and after placeholders
Before: A pull request that changes a button's colour and layout, with no screenshots.
After:

```markdown
## Screenshots
Before: ![before](path-or-link-to-before.png)
After: ![after](path-or-link-to-after.png)
```

The checker fails a UI change with no image placeholder.

## 11. Linked issue is always present
Before: The section is missing because there was no issue.
After: "None" in the section. A missing section and a section that says "None" are different, and only the second tells the reviewer the author looked.

## 12. Vague words are not descriptions
Before: "Misc fixes and cleanup."
After: The title and the changes name the exact fix. The checker flags "fixed stuff", "misc", "cleanup", "various", "etc" and similar phrases.

## 13. Say what was left out on purpose
Before: The description omits a known gap, and the reviewer finds it in production.
After: A line in what-and-why or in risk: "The retry for network errors is not in this change. It will follow in PROJ-1190."

## 14. Describe behaviour, not diff mechanics
Before: "Moved line 42 above line 40."
After: "The header row is written before the empty-sheet check."

## 15. Do not paste the diff or the logs
Before: Forty lines of diff in the description, or a full CI log.
After: A link to the run, and a sentence on the result. The reviewer has the diff already.

## 16. Match the repository's language and terms
Before: "Refactor the wotsit module" in a repository that calls it the "export pipeline".
After: The term the codebase and the issue tracker use. A new name in a description makes the reviewer search for it.

## 17. Keep the check honest
Before: Every WARN is ignored because the score is above 90.
After: Each WARN is read, and each one is either fixed or kept with one sentence on why. A high score with unexplained warnings is not a finished description.

## When not to act
- The change is not in a branch or diff you can read. Ask for the branch name or the commit range.
- The diff is empty or only whitespace. Say so and do not write a description for nothing.
- The pull request is a security fix before disclosure. Write the description with the detail limited to what reviewers need, and ask the author how much to include.
- The description would be published to a public project and the author has not reviewed it. Give the draft and ask for approval before anything is posted.
- The user wants a commit message, not a pull request description. Use the commit message format of the repository.

## What to return
- The description, ready to paste, in the output spec order.
- The path to `pr.md` if saved.
- The checker score, for example "Score: 96/100", with each WARN kept and one sentence on why.
- One line naming any open question for the author, such as a missing issue or an unclear purpose.

## References
- `references/pr-template.md`: the template with each section's rules, and a complete filled example.
- `references/diff-reading.md`: how to read a diff for purpose, risk and test steps, and the commands to get the diff and the commit list.
- `references/title-and-wording.md`: title rules, imperative verbs, the vague-word list the checker uses, and before and after examples.
- `scripts/lint_pr.py`: dependency-free checker for the pull request markdown. Run `python -I scripts/lint_pr.py pr.md`. Samples are in `scripts/examples/`.
