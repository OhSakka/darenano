import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATEGORIES = {"an", "vj", "ca", "pe", "co", "ma", "se"}
OUTPUT = ROOT / "app" / "src" / "main" / "assets" / "index.html"


def read_rounds():
    rounds = []
    lines = (ROOT / "game" / "rounds.txt").read_text(encoding="utf-8").splitlines()
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        fields = line.split("|")
        valid = len(fields) == 8 and fields[0] in "123" and fields[4] in CATEGORIES and fields[7] in CATEGORIES
        if not valid:
            raise SystemExit(f"rounds.txt line {number} is malformed: {line}")
        rounds.append([int(fields[0])] + fields[1:])
    return rounds


def encode(rounds):
    payload = json.dumps(rounds, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return base64.b64encode(payload).decode("ascii")[::-1]


def main():
    rounds = read_rounds()
    template = (ROOT / "game" / "template.html").read_text(encoding="utf-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(template.replace("__DATA__", encode(rounds)), encoding="utf-8")
    print(f"{len(rounds)} rounds -> {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
