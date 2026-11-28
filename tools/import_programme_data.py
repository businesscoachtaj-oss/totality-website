#!/usr/bin/env python3
"""Imports programme data from the Livewell repo for the programme pages (29 Nov 2026).

Reads the Totality Training library export and the built PDFs from Livewell's
scripts/programme-files/out, and writes:
  * data/programme_versions.json: every version of every shop programme (days, level, weeks,
    workout length, blocks, the week's sessions and how to progress). Used by the Learn more pages.
  * img/programmes/<key>-cover.webp, -plan.webp, -week-1.webp: real pages from one version's PDF.

Exercise lists are left out on purpose, so the pages show how a programme runs without giving it away.

Usage:
  python3 tools/import_programme_data.py --out ../livewell/scripts/programme-files/out [--images]
Then rebuild: python3 tools/build_programmes_page.py && python3 tools/apply_chrome.py programmes.html programmes/*.html
"""
import argparse
import json
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOP = json.loads((ROOT / "data" / "programmes.json").read_text())
KEYS = [i["key"] for g in SHOP["groups"] for i in g["items"]]
LEVELS = ["Beginner", "Intermediate", "Advanced"]


def sample_days(days):
    """The version shown in the page images: 4 days if there are plenty of options, else the middle one."""
    if 4 in days and len(days) > 3:
        return 4
    if len(days) == 2:
        return days[0]
    return days[len(days) // 2]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="Livewell scripts/programme-files/out")
    ap.add_argument("--images", action="store_true", help="also render the page images from the PDFs")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    lib = json.loads((out / "library.json").read_text())

    data = {}
    for k in KEYS:
        vs = sorted((p for p in lib if p["split"] == k), key=lambda p: (p["days"], LEVELS.index(p["level"])))
        progs = []
        versions = []
        for p in vs:
            later = sorted(p.get("blocks", []), key=lambda b: b["from"])
            blocks = [[1, (p.get("firstBlock") or {}).get("label")]] + [[b["from"], b.get("label")] for b in later]
            prog = p.get("progression") or "add a rep each week while reps stay in range, then add weight and start again."
            if prog not in progs:
                progs.append(prog)
            # ADDED (29 Nov 2026): reps in reserve for each week, for the kinds of effort this version uses.
            used = set()
            for ss in [p["sessions"]] + [b["sessions"] for b in later]:
                for s in ss:
                    for it in s["items"]:
                        if it.get("effort"):
                            used.add(it["effort"])
            kinds = [k for k in ("heavy", "lift", "isolation", "core") if k in used]
            rir = [[(wk.get("rir") or {}).get(k) for k in kinds] for wk in (p.get("weekly") or [])]
            versions.append({
                "d": p["days"], "l": p["level"], "w": p["weeks"], "m": p.get("minutes") or 60,
                "b": blocks, "p": progs.index(prog),
                "s": [[s["name"], s.get("focus", "")] for s in p["sessions"]],
                "k": kinds, "r": rir, "f": "failure" in used,
            })
        days = sorted({v["d"] for v in versions})
        data[k] = {"days": days, "sample": sample_days(days), "progressions": progs, "versions": versions}

    (ROOT / "data" / "programme_versions.json").write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False))
    print(f"wrote data/programme_versions.json: {len(data)} programmes, {sum(len(v['versions']) for v in data.values())} versions")

    if not a.images:
        return
    from PIL import Image
    img_dir = ROOT / "img" / "programmes"
    img_dir.mkdir(parents=True, exist_ok=True)
    for k, v in data.items():
        pdf = out / "pdf" / f"{k}-{v['sample']}-intermediate.pdf"
        with tempfile.TemporaryDirectory() as tmp:
            # Page 1 is the cover, page 2 the plan, page 4 the first week.
            for page, name in ((1, "cover"), (2, "plan"), (4, "week-1")):
                stem = pathlib.Path(tmp) / name
                subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "110", "-png", "-singlefile",
                                str(pdf), str(stem)], check=True)
                im = Image.open(f"{stem}.png").convert("RGB")
                im = im.resize((1287, round(im.height * 1287 / im.width)), Image.LANCZOS)
                im.save(img_dir / f"{k}-{name}.webp", "WEBP", quality=72, method=6)
        print("images", k, v["sample"])


if __name__ == "__main__":
    main()
