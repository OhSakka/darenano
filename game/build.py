import base64
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "game"
ASSETS = ROOT / "app" / "src" / "main" / "assets"
CATEGORIES = {"an", "vj", "ca", "pe", "co", "ma", "se"}
FIREBASE_KEYS = {"apiKey", "authDomain", "databaseURL", "projectId", "appId"}


def read_rounds():
    rounds = []
    lines = (GAME / "rounds.txt").read_text(encoding="utf-8").splitlines()
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        fields = line.split("|")
        spoiler = len(fields) == 9 and fields[8] == "s"
        valid = len(fields) in (8, 9) and fields[0] in "123" and fields[4] in CATEGORIES and fields[7] in CATEGORIES
        if not valid or (len(fields) == 9 and not spoiler):
            raise SystemExit(f"rounds.txt line {number} is malformed: {line}")
        rounds.append([int(fields[0])] + fields[1:8] + [1 if spoiler else 0])
    return rounds


def encode(rounds):
    payload = json.dumps(rounds, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return base64.b64encode(payload).decode("ascii")[::-1]


def read_firebase_config():
    path = GAME / "firebase-config.json"
    if not path.exists():
        return "null"
    config = json.loads(path.read_text(encoding="utf-8"))
    missing = FIREBASE_KEYS - config.keys()
    if missing:
        raise SystemExit(f"firebase-config.json is missing: {', '.join(sorted(missing))}")
    return json.dumps(config, separators=(",", ":"))


def main():
    rounds = read_rounds()
    firebase = read_firebase_config()
    page = (GAME / "template.html").read_text(encoding="utf-8")
    page = page.replace("__DATA__", encode(rounds)).replace("__FIREBASE__", firebase)
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "index.html").write_text(page, encoding="utf-8")
    for script in (GAME / "vendor").glob("*.js"):
        shutil.copy(script, ASSETS / script.name)
    online = "enabled" if firebase != "null" else "disabled"
    print(f"{len(rounds)} rounds, online mode {online} -> {ASSETS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
