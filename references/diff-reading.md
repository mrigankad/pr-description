# Reading a diff for a pull request description

The description answers three questions the diff cannot: why the change exists, how to check it, and how to undo it. Read the diff for the answers, not for a summary of lines.

## Commands

Read-only commands for a Git repository. Replace the branch names with the real ones.

```sh
# Files changed against the base branch
git diff --stat origin/main...HEAD

# Full diff, for reading
git diff origin/main...HEAD

# Commit messages in the branch
git log origin/main..HEAD --pretty=format:'%h %s%n%b---'

# Files that changed behaviour-relevant areas: config, schema, migrations
git diff --name-only origin/main...HEAD | grep -E 'config|schema|migration|\.env' || true

# Tests changed or added
git diff --name-only origin/main...HEAD | grep -E 'test|spec' || true
```

The three-dot form compares against the common ancestor, so the base branch's own new commits do not appear in the output.

## Step 1: sort the files

Group the changed files into these buckets:

| Bucket | Examples | What it tells the description |
|---|---|---|
| Behaviour | source files for the feature | The changes list |
| Tests | test and spec files | The how-to-test section and the automated command |
| Config and schema | config files, migrations, env samples | The risk and migration lines |
| UI | templates, styles, components, icons | The screenshots section |
| Docs and generated | README, lockfiles, generated code | Usually left out of the changes list |

A lockfile change alone is a dependency change. Name the dependency and the reason in the changes list if it affects behaviour; otherwise leave it out.

## Step 2: find the purpose

Work out the purpose from these sources, in order:

1. The linked issue, if there is one. Its first paragraph usually states the problem.
2. The commit messages. Squash messages often carry the purpose in their body.
3. The tests. A new test usually describes the behaviour that was missing.
4. The code. Read the changed functions and their callers, not only the lines that changed.

Write the purpose in one sentence before writing any other section. If the sentence needs "and", the pull request may hold two purposes. Say so in the description or split the work.

## Step 3: derive the test steps

For each behaviour change, write one test step:

1. Set up the starting state the test needs.
2. Do the action that exercises the change.
3. Write the result a correct build shows.

Use the tests in the diff as the source of the setup. When there are no tests for the change, the steps are manual, and the description says so.

## Step 4: rate the risk

Use these questions:

- Does it change stored data, a schema or a migration? If yes, risk is at least medium.
- Does it change a public API, command or config key? If yes, risk is at least medium and the migration is named.
- Does it touch an authentication, payment or permission path? If yes, risk is high unless tests cover it well.
- Is the change behind a flag or limited to one screen? That lowers the risk, and the description should say so.
- Otherwise: low.

## Step 5: write the rollback

A rollback is a specific action. Choose the one that fits:

- Revert the commit and redeploy.
- Turn off the flag named in the change.
- Restore the old config value, named exactly.
- Run the down migration, named exactly, and say whether it loses data.

"Revert" alone is not a rollback when a migration ran. Name the migration.

## Step 6: check the diff against the description

Before saving:

- Every change bullet appears in the diff.
- No file in the diff is missing from the description, unless it is generated or formatting.
- The test steps use names the UI or the command actually has.
- The screenshot section matches whether UI files changed.
