"""Validate scripts/<date>.json files and scripts/index.json.

Usage: python3 tools/validate.py [DATE ...]   (no DATE = check every file)
Exit code 0 = OK. Prints every problem found.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def words(text):
    text = text.lower().replace("’", "").replace("'", "")
    text = re.sub(r"[^a-z0-9\s-]", " ", text).replace("-", " ")
    return text.split()


def check(path):
    errs = []
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"{path.name}: JSON 오류 {e}"]
    date = path.stem
    if doc.get("date") != date:
        errs.append(f"{path.name}: date 필드({doc.get('date')})가 파일명과 다름")
    for k in ("topic", "source", "readings", "soundPair"):
        if k not in doc:
            errs.append(f"{path.name}: {k} 없음")
    src = doc.get("source") or {}
    if not str(src.get("url", "")).startswith("https://"):
        errs.append(f"{path.name}: source.url이 https://로 시작하지 않음")
    readings = doc.get("readings") or []
    news = [r for r in readings if r.get("kind") == "news"]
    if not news:
        errs.append(f"{path.name}: kind=news reading 없음")
    for r in news:
        plain, marked = r.get("plain", ""), r.get("marked", "")
        pw = words(plain)
        mw = words(marked.replace("**", "").replace("/", " "))
        if not 100 <= len(pw) <= 190:
            errs.append(f"{path.name}: 평문 {len(pw)}단어 (130~160 목표)")
        if pw != mw:
            i = next((i for i, (a, b) in enumerate(zip(pw, mw)) if a != b), min(len(pw), len(mw)))
            errs.append(f"{path.name}: 표시본·평문 단어 불일치 — {i}번째 단어 근처: 평문 {pw[i:i+4]} / 표시본 {mw[i:i+4]}")
        if re.search(r"\d", plain):
            errs.append(f"{path.name}: 평문에 숫자가 있음 — 영어 단어로 풀어 쓸 것")
        if len(r.get("vocab") or []) != 3:
            errs.append(f"{path.name}: vocab은 3개")
        if not r.get("summary"):
            errs.append(f"{path.name}: summary 없음")
    site = [r for r in readings if r.get("kind") == "site"]
    if len(site) > 1:
        errs.append(f"{path.name}: kind=site reading은 하나만")
    for r in site:
        plain, marked = r.get("plain", ""), r.get("marked", "")
        pw = words(plain)
        mw = words(marked.replace("**", "").replace("/", " "))
        if not 60 <= len(pw) <= 140:
            errs.append(f"{path.name}: 현장 원고 {len(pw)}단어 (80~120 목표)")
        if pw != mw:
            i = next((i for i, (a, b) in enumerate(zip(pw, mw)) if a != b), min(len(pw), len(mw)))
            errs.append(f"{path.name}: 현장 표시본·평문 단어 불일치 — {i}번째 근처: 평문 {pw[i:i+4]} / 표시본 {mw[i:i+4]}")
        if re.search(r"\d", plain):
            errs.append(f"{path.name}: 현장 평문에 숫자가 있음 — 영어 단어로 풀어 쓸 것")
        for k in ("scene", "situation", "summary"):
            if not r.get(k):
                errs.append(f"{path.name}: 현장 reading에 {k} 없음")
        if len(r.get("vocab") or []) != 3:
            errs.append(f"{path.name}: 현장 vocab은 3개")
    sp = doc.get("soundPair") or {}
    if len(sp.get("pairs") or []) != 6:
        errs.append(f"{path.name}: soundPair.pairs는 6쌍")
    return errs


def main():
    files = [SCRIPTS / f"{d}.json" for d in sys.argv[1:]] or sorted(SCRIPTS.glob("????-??-??.json"))
    errs = []
    for f in files:
        if not f.exists():
            errs.append(f"{f.name}: 파일 없음")
            continue
        errs += check(f)
    try:
        idx = json.loads((SCRIPTS / "index.json").read_text(encoding="utf-8"))
        dates = idx.get("dates", [])
        on_disk = sorted(p.stem for p in SCRIPTS.glob("????-??-??.json"))
        if sorted(dates) != on_disk:
            errs.append(f"index.json dates가 파일 목록과 다름: index={sorted(dates)} files={on_disk}")
        if any(not DATE_RE.match(d) for d in dates):
            errs.append("index.json에 날짜 형식이 아닌 값이 있음")
    except Exception as e:  # noqa: BLE001
        errs.append(f"index.json 오류 {e}")
    for e in errs:
        print("FAIL", e)
    print("OK" if not errs else f"{len(errs)} problem(s)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
