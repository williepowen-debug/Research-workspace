#!/usr/bin/env python3
"""Bounded, digest-checked UTF-8 reads. One page per tool call; continue to EOF."""
import argparse
import hashlib
import json
import re
from pathlib import Path

PAGE_CHARS = 6000
PAGE_TEXT_BYTES = 6000  # Serialized text only; leave room for the JSON envelope.
ORCH_VIEW = "orch-compact-v1"
ORCH_RENDER_REVISION = b"2"  # Matcher changes alter offsets even on unchanged source.
ORCH_HEADER = re.compile(
    r"ORCH_LOG closeout evidence — \d{4}-\d{2}-\d{2} \+ unresolved prior touches; "
    r"attributed records, not native receipt authentication\n")
GAP_REASON = "missing or duplicate structured closeout evidence"
GAP_ROW = re.compile(
    r"UNKNOWN: (\d{4}-\d{2}-\d{2} [^\r\n]*\S[^\r\n]* touch [1-9][0-9]*"
    r"(?:[A-Za-z][A-Za-z0-9_-]*|-[A-Za-z0-9_-]+)? \[[0-9a-f]{64}\]): "
    + GAP_REASON + r"\n")


def compact_orch(content):
    """Factor only identical gap wording. All identities and other text survive.

    No age, disposition, severity or rc inference. Unknown formats stay verbatim.
    Consecutive runs preserve record order; full logs remain the drill-down source.
    """
    if not ORCH_HEADER.match(content):
        return content, 0
    lines = content.splitlines(keepends=True)
    output, groups, index = [], 0, 0
    while index < len(lines):
        end = index
        identities = []
        while end < len(lines):
            match = GAP_ROW.fullmatch(lines[end])
            if not match:
                break
            identities.append(match.group(1))
            end += 1
        if len(identities) >= 2:
            output.append(f"UNKNOWN (each entry): {GAP_REASON}\n")
            output.extend(f"  {identity}\n" for identity in identities)
            groups += 1
            index = end
        else:
            output.append(lines[index])
            index += 1
    return "".join(output), groups


SECTION_VIEW = "section-v1"
HEADING = re.compile(r"[ ]{0,3}(#{1,6})[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*\r?\n?")
FENCE = re.compile(r"[ ]{0,3}(`{3,}|~{3,})")


def headings(content):
    """(level, title, char offset) for each ATX heading outside fenced code."""
    found, position, fence = [], 0, None
    for line in content.splitlines(keepends=True):
        mark = FENCE.match(line)
        if mark:
            token = mark.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
        elif fence is None:
            match = HEADING.fullmatch(line)
            if match:
                found.append((len(match.group(1)), match.group(2).strip(), position))
        position += len(line)
    return found


def section_page(path, title, offset=0, expected_sha=None):
    """One page of ONE section. Never a whole-document read; never acknowledged."""
    wanted = title.strip().lstrip("#").strip()
    if not wanted:
        raise ValueError("--section needs the heading's text")
    raw = Path(path).read_bytes()
    source_sha = hashlib.sha256(raw).hexdigest()
    sha = hashlib.sha256(SECTION_VIEW.encode() + b"\0" + wanted.encode("utf-8") + b"\0" + raw).hexdigest()
    if offset < 0 or (offset and not expected_sha):
        raise ValueError("Continuation requires a nonnegative offset and --sha256")
    if expected_sha is not None and sha != expected_sha:
        raise ValueError("Source, section or view changed; restart this section without --offset")
    content = raw.decode("utf-8")
    found = headings(content)
    hits = [index for index, (_, text, _) in enumerate(found) if text == wanted]
    if len(hits) != 1:
        raise ValueError(f"--section matched {len(hits)} headings, needs exactly 1: {wanted!r}")
    level, _, start = found[hits[0]]
    stop = next((at for lvl, _, at in found[hits[0] + 1:] if lvl <= level), len(content))
    if offset == 0 and expected_sha is None:
        offset = start
    if not start <= offset <= stop:
        raise ValueError("Offset outside the section")
    end, used = offset, 0
    for char in content[offset:min(stop, offset + PAGE_CHARS)]:
        cost = len(json.dumps(char, ensure_ascii=False)[1:-1].encode("utf-8"))
        if used + cost > PAGE_TEXT_BYTES:
            break
        used += cost
        end += 1
    return {"path": str(Path(path).resolve()), "sha256": sha, "offset": offset,
            "text": content[offset:end], "next_offset": end if end < stop else None,
            "eof": end == stop, "view": SECTION_VIEW, "source_sha256": source_sha,
            "section": wanted, "section_start": start, "section_end": stop,
            "partial": True, "mandatory_read": False}


def page(path, offset=0, expected_sha=None, view="full"):
    if view not in ("full", ORCH_VIEW):
        raise ValueError("Unknown view; read the full log")
    raw = Path(path).read_bytes()
    source_sha = hashlib.sha256(raw).hexdigest()
    # Bind offsets to BOTH the source and representation. A compact offset must
    # never silently resume in the original text (or vice versa).
    sha = source_sha if view == "full" else hashlib.sha256(view.encode() + b"\0" + ORCH_RENDER_REVISION + b"\0" + raw).hexdigest()
    if offset < 0 or (offset and not expected_sha):
        raise ValueError("Continuation requires a nonnegative offset and --sha256")
    if expected_sha is not None and sha != expected_sha:
        raise ValueError("Source or view changed; restart this document at offset 0")
    content = raw.decode("utf-8")
    groups = 0
    if view == ORCH_VIEW:
        content, groups = compact_orch(content)
    if offset > len(content):
        raise ValueError("Offset beyond EOF")
    end, used = offset, 0
    for char in content[offset:offset + PAGE_CHARS]:
        cost = len(json.dumps(char, ensure_ascii=False)[1:-1].encode("utf-8"))
        if used + cost > PAGE_TEXT_BYTES:
            break
        used += cost
        end += 1
    result = {"path": str(Path(path).resolve()), "sha256": sha, "offset": offset,
            "text": content[offset:end], "next_offset": end if end < len(content) else None,
            "eof": end == len(content)}
    if view == ORCH_VIEW:
        result.update(view=view, source_sha256=source_sha, compacted_groups=groups,
                      representation="grouped" if groups else "full-fallback")
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path")
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--sha256")
    ap.add_argument("--view", choices=("full", ORCH_VIEW), default="full",
                    help="Only orch-compact-v1 factors repeated UNKNOWN evidence-gap wording; other text stays full")
    ap.add_argument("--section", help="Read ONE section by its exact heading text; partial, never a completed read")
    ap.add_argument("--read-state", type=Path, help="Optional outside-repo JSON for instruction read receipts")
    ap.add_argument("--context-id", help="New ID after context loss, compaction, handoff or a new session")
    ap.add_argument("--ack-read", action="store_true", help="Acknowledge consumed contiguous EOF using --sha256")
    ap.add_argument("--reuse", action="store_true", help="Reuse acknowledged USER/BOOT instructions retained in this context")
    args = ap.parse_args()
    try:
        if args.section is not None:
            if args.read_state or args.context_id or args.reuse or args.ack_read:
                raise ValueError("A section read is partial: no read-state, receipt or reuse")
            if args.view != "full":
                raise ValueError("--section reads the full text only")
            result = section_page(args.path, args.section, args.offset, args.sha256)
        elif args.read_state:
            from boot_reuse import read_with_state
            result = read_with_state(args.path, page, args.read_state, args.context_id,
                                     args.offset, args.sha256, args.view, args.reuse, args.ack_read)
        else:
            if args.context_id or args.reuse or args.ack_read:
                raise ValueError("Read-state options require --read-state and --context-id")
            result = page(args.path, args.offset, args.sha256, args.view)
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc), "eof": False}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
