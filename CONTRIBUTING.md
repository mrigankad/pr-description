# Contributing to pr-description

- Section headings are part of the contract. Renaming one means changing `references/pr-template.md`, the SKILL.md output spec and `scripts/lint_pr.py` together.
- Vague-word and imperative-verb lists live in `scripts/lint_pr.py` and are explained in `references/title-and-wording.md`.
- Run the checker on both samples before a pull request: `python -I scripts/lint_pr.py scripts/examples/pr.sample.md` should score 100, and the bad sample should keep its FAILs.
- No dashes in prose, no names of companies or people, no AI tool named as the maker of content.
