#!/usr/bin/env python3
"""Lint a pull request description (pr.md).

Usage:
    python -I lint_pr.py pr.md

Expected layout (see references/pr-template.md):
    Title: <title>                      first non-empty line
    ## What and why                     two sentences
    ## Changes                          bullet list
    ## How to test                      numbered steps or checkboxes
    ## Risk and rollback                risk level and rollback
    ## Screenshots                      placeholders for UI changes, or N/A
    ## Linked issue                     #123, a URL, or None

Checks: title length under 72 and imperative wording, vague phrases, required
sections, two sentences in what and why, test steps with expected results,
risk level and rollback, screenshot placeholder for UI changes, linked issue.

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import re

REQUIRED = ["what and why", "changes", "how to test", "risk and rollback",
            "screenshots", "linked issue"]
NON_IMPERATIVE_FIRST = {"added", "fixed", "fixes", "fixing", "adds", "updated", "updates",
                        "updating", "changed", "changes", "removes", "removed", "this",
                        "these", "it", "there", "some", "new", "we", "i", "my", "our",
                        "improved", "improves", "refactored", "refactors"}
ING_OK = {"string", "bring", "sing", "during", "nothing", "thing", "pending", "spring",
          "ring", "king", "wing", "morning", "setting", "ceiling", "evening"}
VAGUE = [r"stuff", r"things", r"misc", r"miscellaneous", r"various", r"some fixes",
         r"minor fixes", r"small fixes", r"more fixes", r"fixed stuff", r"fix stuff",
         r"clean ?up", r"tweaks", r"etc"]
UI_WORDS = r"\b(screen|page|button|layout|css|style|styles|component|modal|view|ui|icon|icons|colou?r|font|dialog|menu|form|template|theme)\b"
HEADING_RE = re.compile(r"^##\s+(.+?)\s*$")
BULLET_RE = re.compile(r"^\s*[-*]\s+\S")
STEP_RE = re.compile(r"^\s*(\d+\.|[-*]\s+\[[ xX]\])\s+\S")
ISSUE_RE = re.compile(r"#\d+\b|https?://\S+/(issues|pull|merge_requests)/\d+")


def sections(text):
    """Map lower-case heading -> body text (until the next ## heading)."""
    out = {}
    current = None
    for line in text.splitlines():
        hm = HEADING_RE.match(line)
        if hm:
            current = hm.group(1).strip().lower()
            out[current] = []
            continue
        if current is not None:
            out[current].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def title_of(text):
    for line in text.splitlines():
        if line.strip():
            m = re.match(r"^\s*Title\s*:\s*(.+?)\s*$", line, re.IGNORECASE)
            return m.group(1) if m else None
    return None


def sentence_count(body):
    parts = [p for p in re.split(r"(?<=[.!?])\s+", body.strip()) if p.strip()]
    return len(parts)


def run(text):
    res = []

    def add(status, msg):
        res.append((status, msg))

    title = title_of(text)
    if not title:
        add("FAIL", "no 'Title:' line on the first line")
    else:
        n = len(title)
        if n < 72:
            add("OK", f"title is {n} characters (under 72)")
        else:
            add("FAIL", f"title is {n} characters; keep it under 72")
        words = re.findall(r"[A-Za-z']+", title)
        first = words[0].lower() if words else ""
        if not first:
            add("FAIL", "title has no words")
        elif first in NON_IMPERATIVE_FIRST:
            add("FAIL", f"title starts with '{first}'; use an imperative verb such as Add, Fix or Keep")
        elif first.endswith("ed") and first not in ("bed", "red"):
            add("FAIL", f"title starts with past tense '{first}'; use the base verb")
        elif first.endswith("ing") and first not in ING_OK:
            add("WARN", f"title starts with '{first}', which may be a gerund; use the base verb")
        elif first.endswith("s") and not first.endswith("ss"):
            add("WARN", f"title starts with '{first}', which may be third person; use the base verb")
        else:
            add("OK", f"title starts with an imperative verb ('{first}')")
        for pat in VAGUE:
            if re.search(r"\b" + pat + r"\b", title, re.IGNORECASE):
                add("FAIL", f"title uses a vague phrase ('{pat.replace('?', '')}'); name the change")
                break

    secs = sections(text)
    for req in REQUIRED:
        if req in secs:
            add("OK", f"section present: {req[0].upper() + req[1:]}")
        else:
            add("FAIL", f"missing section: '## {req[0].upper() + req[1:]}'")

    what = secs.get("what and why", "")
    if what:
        n = sentence_count(what)
        if n == 2:
            add("OK", "what and why has two sentences")
        else:
            add("WARN", f"what and why has {n} sentence(s); aim for exactly two")
    elif "what and why" in secs:
        add("FAIL", "what and why is empty")

    changes = secs.get("changes", "")
    bullets = [ln for ln in changes.splitlines() if BULLET_RE.match(ln)]
    if "changes" in secs:
        if bullets:
            add("OK", f"changes list has {len(bullets)} item(s)")
        else:
            add("FAIL", "changes section has no bullet items")

    how = secs.get("how to test", "")
    steps = [ln for ln in how.splitlines() if STEP_RE.match(ln)]
    if "how to test" in secs:
        if not steps:
            add("FAIL", "how to test has no numbered steps or checkboxes")
        else:
            add("OK", f"how to test has {len(steps)} step(s)")
            if re.search(r"\bexpect(ed|s)?\b|\bshould\b", how, re.IGNORECASE):
                add("OK", "test steps state an expected result")
            else:
                add("WARN", "test steps do not state an expected result")

    risk = secs.get("risk and rollback", "")
    if "risk and rollback" in secs:
        if re.search(r"\b(low|medium|high)\b", risk, re.IGNORECASE):
            add("OK", "risk level stated")
        else:
            add("WARN", "risk level (low, medium or high) not stated")
        if re.search(r"rollback|roll back|revert|restore", risk, re.IGNORECASE):
            add("OK", "rollback stated")
        else:
            add("WARN", "no rollback step in risk and rollback")

    shots = secs.get("screenshots", "")
    changed_text = "\n".join([changes, what, title or ""])
    is_ui = bool(re.search(UI_WORDS, changed_text, re.IGNORECASE))
    has_placeholder = bool(re.search(r"!\[[^\]]*\]\(|<!--\s*screenshot|screenshot\s*:", shots, re.IGNORECASE))
    if "screenshots" in secs:
        if is_ui and not has_placeholder:
            add("FAIL", "UI change with no screenshot placeholder (before and after)")
        elif is_ui:
            add("OK", "UI change has screenshot placeholders")
        elif shots.strip():
            add("OK", "no UI change; screenshot section is N/A or empty by intent")
        else:
            add("WARN", "screenshot section is empty; write N/A for non-UI changes")

    linked = secs.get("linked issue", "")
    if "linked issue" in secs:
        if ISSUE_RE.search(linked):
            add("OK", "linked issue present")
        elif re.search(r"\bnone\b", linked, re.IGNORECASE):
            add("WARN", "linked issue is 'None'; confirm there is no issue to link")
        else:
            add("FAIL", "linked issue has no issue number or URL, and is not 'None'")

    body_wo_title = re.sub(r"^\s*Title\s*:.*$", "", text, count=1, flags=re.MULTILINE)
    found = []
    for pat in VAGUE:
        if re.search(r"\b" + pat + r"\b", body_wo_title, re.IGNORECASE):
            found.append(pat.replace("?", ""))
    if found:
        add("WARN", f"vague phrase in body: {', '.join(found)}")
    else:
        add("OK", "no vague phrases in body")
    return res


def score(res):
    total = len(res)
    if not total:
        return 0
    ok = sum(1 for s, _ in res if s == "OK")
    warn = sum(1 for s, _ in res if s == "WARN")
    return round(100 * (ok + 0.5 * warn) / total)


def main():
    ap = argparse.ArgumentParser(description="Lint a pull request description for required "
                                 "sections, test steps, title and vague wording.")
    ap.add_argument("pr", help="path to the pull request markdown file")
    args = ap.parse_args()
    try:
        with open(args.pr, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        print(f"Could not read {args.pr}: {exc}")
        print("Score: 0/100")
        return 0

    res = run(text)
    print(f"PR description check: {args.pr}")
    print()
    for status, msg in res:
        print(f"[{status:<4}] {msg}")
    ok = sum(1 for s, _ in res if s == "OK")
    warn = sum(1 for s, _ in res if s == "WARN")
    fail = sum(1 for s, _ in res if s == "FAIL")
    print()
    print(f"OK {ok}  WARN {warn}  FAIL {fail}  of {len(res)} checks")
    print(f"Score: {score(res)}/100")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
