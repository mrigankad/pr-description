# Title and wording

## Title rules

1. Imperative mood: the title completes "This pull request will ..." Write "Keep header row when exporting", not "Kept" or "Keeps".
2. Under 72 characters. Aim for 50 to 60.
3. Names the change and its place: the screen, command, module or behaviour.
4. No ticket number as the whole title. The ticket goes in the linked issue section.
5. No trailing full stop.
6. Sentence case. Keep product names, acronyms and code identifiers as they are written.

## Imperative check

The checker reads the first word of the title.

| First word form | Result | Example |
|---|---|---|
| Base verb | OK | Add, Fix, Keep, Remove, Update, Make |
| Past tense (ends in "ed") | FAIL | Fixed, Added, Updated |
| Third person (ends in "s") | WARN | Adds, Fixes, Removes |
| Gerund (ends in "ing") | WARN | Adding, Fixing |
| Pronoun or filler start | FAIL | This, These, It, Some, New, We |

Words that end in "ing" but are not gerunds, such as "String", "Bring" and "Thing", are not flagged.

## Vague words

The checker flags these in the title (FAIL) and in the body (WARN):

- stuff, things, misc, miscellaneous, various
- some fixes, minor fixes, small fixes, more fixes
- fixed stuff, fix stuff, cleanup, clean up, tweaks, etc

Replace each with the change. "Clean up export writer" becomes "Remove duplicate header writes from CSV export" when that is the actual change.

## Before and after titles

| Before | After |
|---|---|
| Fixed the bug in export | Keep header row when exporting empty sheets |
| Misc fixes | Handle empty cart in checkout summary |
| Updating deps | Upgrade the PDF parser to 4.2 to fix table extraction |
| PROJ-1182 | Keep header row when exporting empty sheets |
| This PR adds dark mode and also some icons | Add dark mode to settings |
| Refactor | Split the export writer into header and row modules |

## Body wording

- Name the screen, command or setting the reviewer can see.
- Use the words the product uses in its interface, not the internal module name, unless the reviewer is the module's owner.
- Use the present tense for behaviour: "The writer now writes the header first".
- Avoid "should" when a fact is known. "Should fix the export" is a guess; "Fixes the export" is a claim the test steps must back up.
- Avoid dashes as sentence connectors in the description. Use a full stop or a comma.

## Two-sentence rule

The what-and-why paragraph is two sentences:

1. What changes, in the present tense.
2. Why, as the problem removed or the value gained.

Good: "The CSV writer now writes the header row before checking for data. Empty sheets used to export without it, so the file could not be imported."

Too short: "Fixes empty sheet export." (one sentence, no why)

Too long: a third sentence about the test results belongs in the test section.
