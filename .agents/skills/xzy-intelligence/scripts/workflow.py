"""Check an episode draft or record a user decision for a reviewed version."""
import argparse
import hashlib
import json
import re
from pathlib import Path

STAGES = [
    ("brief.md",),
    ("research/investigation.md", "research/sources.md"),
    ("script/dialogue.md",),
    ("characters/direction.md",),
    ("script/storyboard.md", "script/production-sheet.md"),
]
GRADES = {"Established", "Probable", "Interpretative", "Speculative", "Unresolved", "Falsified"}
APPROVED = "Reviews 1–5 recorded. Production remains separate."


def rows(path, prefix, width):
    result = {}
    for line in path.read_text().splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        key = cells[0]
        if not re.match(r"^[A-Z]\d", key):
            continue
        if (not re.fullmatch(prefix + r"\d{2,}", key) or key in result
                or len(cells) != width or not all(cells)):
            raise ValueError(f"{path.name}: malformed or duplicate row {key}")
        result[key] = cells[1:]
    if not result:
        raise ValueError(f"{path.name}: missing {prefix} rows")
    return result


def timeline(table, seconds):
    end = 0
    for key, (start, stop, *_) in table.items():
        if float(start) != end or not end < float(stop) <= seconds:
            raise ValueError(f"{key}: gap, overlap or invalid time")
        end = float(stop)
    if end != seconds:
        raise ValueError(f"Expected {seconds}s, found {end}s")


def check(folder, stage, seconds):
    if stage < 2:
        return
    sources = rows(folder / STAGES[1][1], "[RG]", 3)
    claims = rows(folder / STAGES[1][0], "C", 4)
    for key, (grade, _, refs) in claims.items():
        if grade not in GRADES:
            raise ValueError(f"{key}: unknown grade")
        if grade == "Unresolved" and refs == "-":
            continue
        for ref in refs.split():
            if not ref.startswith("R") or ref not in sources or "https://" not in sources[ref][0]:
                raise ValueError(f"{key}: missing independent reference {ref}")
    if stage < 3:
        return
    lines = rows(folder / STAGES[2][0], "L", 7)
    timeline(lines, seconds)
    for key, (_, _, _, _, refs, _) in lines.items():
        if refs != "-" and not set(refs.split()) <= claims.keys():
            raise ValueError(f"{key}: unknown claim")
    if stage < 5:
        return
    scenes = rows(folder / STAGES[4][0], "S", 7)
    sheet = rows(folder / STAGES[4][1], "S", 5)
    timeline(scenes, seconds)
    if list(sheet) != list(scenes):
        raise ValueError("Production scene order differs from board")
    if [line for row in scenes.values() for line in row[2].split()] != list(lines):
        raise ValueError("Board must cover each dialogue line once in order")
    for key, (start, end, ids, *_) in scenes.items():
        group = ids.split()
        if float(start) != float(lines[group[0]][0]) or float(end) != float(lines[group[-1]][1]):
            raise ValueError(f"{key}: scene does not match dialogue timing")
        if sheet[key][1].split() != [line + ".wav" for line in group]:
            raise ValueError(f"{key}: voice file mismatch")


def review(folder, approve=None, full=False):
    path = folder / "episode-manifest.json"
    manifest = json.loads(path.read_text())
    approvals = manifest["approvals"]
    seconds = manifest["seconds"]
    if not 0 < seconds < float("inf"):
        raise ValueError("Invalid duration")
    if (full or approve) and not (folder / "reviews/feedback-log.md").is_file():
        raise ValueError("Missing reviews/feedback-log.md")
    pending = None
    version = hashlib.sha256(json.dumps([manifest["id"], manifest["title"], seconds]).encode())
    for number, files in enumerate(STAGES, 1):
        contents = {name: (folder / name).read_bytes() if (folder / name).is_file() else b""
                    for name in files}
        missing = [name for name, data in contents.items() if not data.strip()]
        if missing:
            message = f"Draft review {number}: supply {', '.join(missing)}"
            if full or approve:
                raise ValueError(message)
            return message
        for data in contents.values():
            version.update(hashlib.sha256(data).digest())
        if full and number == len(STAGES):
            check(folder, number, seconds)
        digest = version.hexdigest()
        if approvals.get(str(number)) == digest or pending:
            continue
        if not full:
            check(folder, number, seconds)
        if not approve:
            pending = f"Pending review {number} {digest}"
            if full:
                continue
            return pending
        if list(approve) != [str(number), digest]:
            raise ValueError("Wrong review number or stale version")
        manifest["approvals"] = {str(i): approvals[str(i)] for i in range(1, number)}
        manifest["approvals"][str(number)] = digest
        path.write_text(json.dumps(manifest, indent=2) + "\n")
        return f"Recorded review {number} {digest}"
    if approve:
        raise ValueError("No pending storyboard reviews")
    return pending or APPROVED


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--approve", nargs=2, metavar=("NUMBER", "DIGEST"))
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        print(review(args.episode, args.approve, args.check))
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.error(str(error))
