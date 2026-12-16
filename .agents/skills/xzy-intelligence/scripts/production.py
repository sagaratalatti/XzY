"""Export approved production cues locally. Measure PCM WAVs when present."""
import argparse
import csv
import json
import re
import sys
import wave
from pathlib import Path

from workflow import APPROVED, review, rows


def cues(folder):
    status = review(folder, full=True)
    if status != APPROVED:
        raise ValueError(status)
    version = json.loads((folder / "episode-manifest.json").read_text())["approvals"]["5"]
    script = folder / "script"
    lines = rows(script / "dialogue.md", "L", 7)
    board = rows(script / "storyboard.md", "S", 7)
    sheet = rows(script / "production-sheet.md", "S", 5)
    result = []
    for scene, (_, _, ids, *_) in board.items():
        route, names, prompt, portrait = sheet[scene]
        for key, name in zip(ids.split(), names.split()):
            start, end, speaker, words, _, note = lines[key]
            deadline = re.search(r"\bSpeak by (\d+(?:\.\d+)?)s\b", note)
            stop = deadline[1] if deadline else end
            if not float(start) < float(stop) <= float(end):
                raise ValueError(f"{key}: invalid speech deadline")
            audio = folder / "audio" / name
            duration = "pending"
            if audio.is_file():
                with wave.open(str(audio), "rb") as source:
                    duration = source.getnframes() / source.getframerate()
                if not 0 < duration <= float(stop) - float(start):
                    raise ValueError(f"{key}: {duration:.3f}s recording outside {start}–{stop}s slot")
            result.append([scene, route, key, speaker, start, stop, end, name, duration,
                           words, note, prompt, portrait, version])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path)
    args = parser.parse_args()
    try:
        data = cues(args.episode)
    except (ValueError, OSError, KeyError, TypeError, EOFError, wave.Error) as error:
        parser.error(str(error))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["Scene", "Scene route", "Line", "Speaker", "Start s", "Speak by s",
                     "Slot end s", "Voice file", "Recorded s", "Dialogue", "Performance",
                     "Scene prompt", "Portrait adjustment", "Review 5 digest"])
    writer.writerows(data)
