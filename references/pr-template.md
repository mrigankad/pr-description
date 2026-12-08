# Pull request description template

Save as `pr.md`. The checker reads the title from the first line and the sections by their headings.

## Template

```markdown
Title: <imperative, under 72 characters>

## What and why
<Sentence one: what changes.> <Sentence two: why it matters or what problem it removes.>

## Changes
- <one change a reviewer will see>
- <another change>

## How to test
1. <step a stranger can follow>
   Expected: <the result>
2. <next step>
   Expected: <the result>

Automated: <test command, if one exists>

## Risk and rollback
Risk: <low | medium | high>. <why, in one or two sentences>
Rollback: <exact steps, for example "revert this commit and redeploy">
Migration: <none, or the exact config, data or schema change>

## Screenshots
<For UI changes:>
Before: ![before](<link or path>)
After: ![after](<link or path>)

<For other changes:> N/A, no UI change.

## Linked issue
Closes #<number>
```

## Section rules

| Section | Must have | Checker |
|---|---|---|
| Title | Plain text on the first line, imperative, under 72 characters | FAIL if missing, too long, past tense or vague |
| What and why | Exactly two sentences | FAIL if empty, WARN if not two |
| Changes | At least one bullet | FAIL if no bullet |
| How to test | At least one numbered step or checkbox, each with an expected result | FAIL if no step, WARN if no "expected" |
| Risk and rollback | A risk level and a rollback | WARN if either is missing |
| Screenshots | Image placeholders for UI changes, "N/A" otherwise | FAIL for UI change with no placeholder |
| Linked issue | An issue number or URL, or "None" | FAIL if neither, WARN for "None" |

## Filled example

```markdown
Title: Keep header row when exporting empty sheets

## What and why
Empty sheets exported without their header row, so the CSV could not be imported into the spreadsheet tool. The writer now writes the header before it checks for rows.

## Changes
- Write the header row before the empty-sheet check in the CSV writer
- Add a test for an empty sheet with three headers

## How to test
1. Create a sheet with three headers and no rows.
   Expected: the sheet appears in the list with its name.
2. Export the sheet as CSV.
   Expected: the download starts within 2 seconds and the file has one line with the three headers.

Automated: `npm test -- export`

## Risk and rollback
Risk: low. Only the CSV writer changes, and no stored data is affected.
Rollback: revert this commit and redeploy.
Migration: none.

## Screenshots
N/A, no UI change.

## Linked issue
Closes #419
```

## Checklist before saving

- [ ] Title is imperative, under 72 characters, and names the change.
- [ ] What and why has two sentences.
- [ ] Every change bullet is something a reviewer can find in the diff.
- [ ] Every test step has an expected result.
- [ ] Risk has a level, a reason and a rollback.
- [ ] Any migration is named.
- [ ] UI changes have before and after placeholders.
- [ ] The issue is linked, or the section says "None".
