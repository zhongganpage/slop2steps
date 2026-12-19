"""Print a read-only JSON snapshot of eligible slop2steps text. Python 3.9+."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

PASSAGE = re.compile(r"## (P\d{3,})\b")
STEP = re.compile(r"### (?:Step (\d+) +[—–-] +)?(P\d{3,}-S\d{3,})\b")
REMARK = re.compile(r"#### (P\d{3,}-S\d{3,}-R\d{3,})\b")
ANCHOR = re.compile(r"""<a\s+(?:name|id)=['"]p\d+(?:-s\d+)?['"]""", re.I)
STATUS = re.compile(r"\*\*Reading status\*\*\s+(?:`(read|unread)`|(read|unread))\s*$")
META = re.compile(r"^\*\*(?:Reading status|Revision|Review state|Origin)\*\*")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
DETAILS = re.compile(r"</?details\b[^>]*>", re.I)
REFERENCE = re.compile(r"\bP\d{3,}-S\d{3,}(?:-R\d{3,})?\b", re.I)


def visible_lines(text):
    """Ignore hidden source records. Literal examples cannot declare fields."""
    fence = None
    depth = 0
    comment = False
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if not depth:
                yield number, line, False
            if re.fullmatch(r" {0,3}" + fence[0] + "{%d,}" % len(fence) + r"\s*", line):
                fence = None
            continue
        match = FENCE.match(line)
        if match and not comment:
            fence = match[1]
            if not depth:
                yield number, line, False
            continue
        if comment or "<!--" in line:
            for token in re.findall(r"<!--|-->", line):
                comment = token == "<!--"
            continue
        tags = DETAILS.findall(line)
        if tags:
            for tag in tags:
                depth += -1 if tag.startswith("</") else 1
                if depth < 0:
                    raise ValueError(f"Unmatched details tag on line {number}")
            continue
        if depth == 0:
            yield number, line, True
    if fence or depth or comment:
        raise ValueError("Unclosed fence, details block or comment. Check the step boundaries.")


def snapshot(raw):
    kept, seen = [], set()
    passage = item = remark = None
    statuses = []
    before = False
    order = 0

    def finish():
        if item is None:
            return
        if len(statuses) > 1 or None in statuses:
            raise ValueError(f"Ambiguous reading status at step beginning on line {item['line']}")
        if statuses == ["read"]:
            for part in [item, *item["remarks"]]:
                part["text"] = "\n".join(part["text"]).strip()
            kept.append(item)

    for number, line, structural in visible_lines(raw.decode("utf-8-sig")):
        if before:
            if structural and line.startswith("**After**"):
                before = False
            elif structural and (STEP.match(line) or PASSAGE.match(line) or ANCHOR.match(line)):
                raise ValueError(f"Unbounded Before block near line {number}")
            else:
                continue
        if structural and (re.match(r"^ {0,3}#{1,3}(?:\s|$)", line) or ANCHOR.match(line)):
            finish()
            item = remark = None
            statuses = []
            if re.match(r"^ {0,3}#{1,2}(?:\s|$)", line):
                p = PASSAGE.match(line)
                passage = p[1] if p else None
            step = STEP.match(line)
            if step and not passage:
                raise ValueError(f"Missing passage for step on line {number}")
            if step:
                order += 1
                sid = step[2]
                if not sid.startswith(passage + "-") or sid in seen:
                    raise ValueError(f"Check the step ID and passage on line {number}")
                seen.add(sid)
                item = dict(id=sid, number=int(step[1] or order), line=number,
                            heading=line, text=[], remarks=[])
            continue
        if item is None:
            continue
        if structural:
            if remark is None and line.startswith("**Before**"):
                before = True
                continue
            match = REMARK.match(line)
            if match:
                rid = match[1]
                if not rid.startswith(item["id"] + "-R") or rid in seen:
                    raise ValueError(f"Check the remark ID and parent on line {number}")
                seen.add(rid)
                remark = dict(id=rid, line=number, text=[])
                item["remarks"].append(remark)
                continue
            if remark is None and META.match(line):
                # A status may share a line with the revision and review state.
                for field in re.split(r"\s+[·|]\s+", line):
                    if field.startswith("**Reading status**"):
                        status = STATUS.fullmatch(field)
                        statuses.append((status[1] or status[2]) if status else None)
        (remark or item)["text"].append(line)
    if before:
        raise ValueError("Missing After field for the final Before block")
    finish()
    if not order:
        raise ValueError("No standard passage and step headings found. Check the format.")
    return {"sha256": hashlib.sha256(raw).hexdigest(), "steps": kept}


def verify(selection, digest, documents):
    """Check file identity and literal IDs. The agent must still check meaning."""
    if selection["sha256"] != digest.lower():
        raise ValueError("The note changed. Select the read steps again.")
    steps = selection["steps"]
    if not steps:
        raise ValueError("Nothing is marked read.")
    step_ids = {step["id"] for step in steps}
    allowed = step_ids | {r["id"] for step in steps for r in step["remarks"]}
    for name, text in documents.items():
        found = {m.upper() for m in REFERENCE.findall(text)}
        if found - allowed:
            raise ValueError(f"{name} cites an excluded or unknown step or remark.")
        if step_ids - found:
            raise ValueError(f"{name} lacks a selected step ID. Check coverage and extraction.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("note", type=Path)
    parser.add_argument("--verify", nargs=3, metavar=("SHA256", "TEX", "TEXT"),
                        help="Check note integrity and IDs in TeX and extracted PDF text.")
    args = parser.parse_args()
    try:
        result = snapshot(args.note.read_bytes())
        if args.verify:
            digest, tex, extracted = args.verify
            verify(result, digest, {"LaTeX": Path(tex).read_text(encoding="utf-8-sig"),
                                    "PDF text": Path(extracted).read_text(encoding="utf-8-sig")})
            print("Note hash and literal step ID checks passed.")
            return
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    sys.stdout.buffer.write((json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
