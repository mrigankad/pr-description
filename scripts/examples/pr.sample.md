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
