#!/usr/bin/env python3
"""footage_search.py - cari dan unduh footage dari Pexels / Pixabay.

Hanya library standar Python. API key dibaca dari environment
(PEXELS_API_KEY, PIXABAY_API_KEY) atau dari file ~/.ai-clipping/.env
(baris KEY=nilai). Key TIDAK PERNAH dicetak.

Contoh:
  python3 footage_search.py --query "rain window night" --count 5
  python3 footage_search.py --query "city lights bokeh" --provider pexels \
      --orientation portrait --min-duration 4 --download ~/.ai-clipping/footage
Output: JSON di stdout (progress/error di stderr).
"""
import argparse, csv, datetime, json, os, sys, time
import urllib.error, urllib.parse, urllib.request

LOG_DEFAULT = os.path.expanduser("~/.ai-clipping/footage-log.csv")
ENV_FILE = os.path.expanduser("~/.ai-clipping/.env")
UA = "footage-finder/1.0 (+local agent skill)"
LICENSE = {
    "pexels": "Pexels License (https://www.pexels.com/license/)",
    "pixabay": "Pixabay Content License (https://pixabay.com/service/license-summary/)",
}
LOG_FIELDS = ["date", "provider", "id", "page_url", "author", "query",
              "duration", "width", "height", "license", "file"]


def eprint(*a):
    print(*a, file=sys.stderr)


def load_env_file():
    vals = {}
    try:
        with open(ENV_FILE, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                vals[k.strip()] = v.strip().strip('"').strip("'")
    except OSError:
        pass
    return vals


def get_key(name):
    return os.environ.get(name) or load_env_file().get(name)


def http_json(url, headers=None, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def orientation_ok(w, h, want):
    if want == "any" or not w or not h:
        return True
    return (h >= w) if want == "portrait" else (w >= h)


def search_pexels(query, per_page, orientation):
    key = get_key("PEXELS_API_KEY")
    if not key:
        eprint("PEXELS_API_KEY tidak ada, lewati Pexels.")
        return []
    params = {"query": query, "per_page": min(per_page * 3, 80)}
    if orientation in ("portrait", "landscape"):
        params["orientation"] = orientation
    data = http_json("https://api.pexels.com/videos/search?" + urllib.parse.urlencode(params),
                     headers={"Authorization": key})
    return parse_pexels(data)


def parse_pexels(data):
    out = []
    for v in data.get("videos", []):
        files = [f for f in v.get("video_files", []) if f.get("file_type") == "video/mp4" and f.get("link")]
        if not files:
            continue
        out.append({
            "provider": "pexels", "id": str(v["id"]), "page_url": v.get("url", ""),
            "author": (v.get("user") or {}).get("name", ""),
            "duration": v.get("duration") or 0,
            "width": v.get("width") or 0, "height": v.get("height") or 0,
            "files": [{"w": f.get("width") or 0, "h": f.get("height") or 0, "url": f["link"]} for f in files],
        })
    return out


def search_pixabay(query, per_page, orientation):
    key = get_key("PIXABAY_API_KEY")
    if not key:
        eprint("PIXABAY_API_KEY tidak ada, lewati Pixabay.")
        return []
    params = {"key": key, "q": query, "per_page": max(3, min(per_page * 3, 200)), "safesearch": "true"}
    data = http_json("https://pixabay.com/api/videos/?" + urllib.parse.urlencode(params))
    return parse_pixabay(data)


def parse_pixabay(data):
    out = []
    for h in data.get("hits", []):
        vids = h.get("videos") or {}
        files = [{"w": s.get("width") or 0, "h": s.get("height") or 0, "url": s["url"]}
                 for s in vids.values() if isinstance(s, dict) and s.get("url")]
        if not files:
            continue
        best = max(files, key=lambda f: f["w"] * f["h"])
        out.append({
            "provider": "pixabay", "id": str(h["id"]), "page_url": h.get("pageURL", ""),
            "author": h.get("user", ""), "duration": h.get("duration") or 0,
            "width": best["w"], "height": best["h"], "files": files,
        })
    return out


def pick_file(item, orientation):
    """Pilih file mp4 yang paling dekat ke 1080p (1080x1920 portrait atau 1920x1080)."""
    target = 1920 if orientation == "portrait" else 1080
    def score(f):
        side = f["h"] if orientation == "portrait" else f["h"]
        pen = 0 if side >= 1080 else 1000
        return pen + abs(side - target)
    return min(item["files"], key=score)


def seen_ids(log_path):
    seen = set()
    try:
        with open(log_path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                seen.add((row["provider"], row["id"]))
    except OSError:
        pass
    return seen


def append_log(log_path, rows):
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    new = not os.path.exists(log_path)
    with open(log_path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
        if new:
            w.writeheader()
        w.writerows(rows)


def download(url, dest, timeout=120):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    tmp = dest + ".part"
    with urllib.request.urlopen(req, timeout=timeout) as r, open(tmp, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
    os.replace(tmp, dest)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--query", required=True, help="kata kunci (Inggris lebih banyak hasil)")
    ap.add_argument("--provider", choices=["pexels", "pixabay", "both"], default="both")
    ap.add_argument("--count", type=int, default=5, help="jumlah hasil akhir")
    ap.add_argument("--orientation", choices=["portrait", "landscape", "any"], default="portrait")
    ap.add_argument("--min-duration", type=float, default=3)
    ap.add_argument("--max-duration", type=float, default=30)
    ap.add_argument("--download", metavar="DIR", help="folder tujuan unduhan (tanpa ini hanya mencari)")
    ap.add_argument("--log", default=LOG_DEFAULT, help="path footage-log.csv")
    ap.add_argument("--allow-repeat", action="store_true", help="izinkan footage yang sudah pernah dipakai")
    a = ap.parse_args()

    results = []
    for prov, fn in (("pexels", search_pexels), ("pixabay", search_pixabay)):
        if a.provider in (prov, "both"):
            try:
                results += fn(a.query, a.count, a.orientation)
            except (urllib.error.URLError, TimeoutError, ValueError) as e:
                eprint(f"{prov}: gagal ({e})")
            time.sleep(0.3)

    seen = set() if a.allow_repeat else seen_ids(a.log)
    picked = []
    for it in results:
        if (it["provider"], it["id"]) in seen:
            continue
        if not (a.min_duration <= (it["duration"] or 0) <= a.max_duration):
            continue
        if not orientation_ok(it["width"], it["height"], a.orientation):
            continue
        picked.append(it)
        if len(picked) >= a.count:
            break

    out, log_rows = [], []
    for it in picked:
        f = pick_file(it, a.orientation)
        rec = {k: it[k] for k in ("provider", "id", "page_url", "author", "duration")}
        rec.update(width=f["w"], height=f["h"], license=LICENSE[it["provider"]], file="")
        if a.download:
            os.makedirs(os.path.expanduser(a.download), exist_ok=True)
            dest = os.path.join(os.path.expanduser(a.download), f"{it['provider']}_{it['id']}.mp4")
            try:
                download(f["url"], dest)
                rec["file"] = dest
            except (urllib.error.URLError, TimeoutError, OSError) as e:
                eprint(f"unduh gagal {it['provider']}:{it['id']} ({e})")
                rec["error"] = str(e)
                out.append(rec)
                continue
            log_rows.append({"date": datetime.date.today().isoformat(), "query": a.query, **{k: rec[k] for k in
                             ("provider", "id", "page_url", "author", "duration", "width", "height", "license", "file")}})
        else:
            rec["download_url"] = f["url"]
        out.append(rec)

    if log_rows:
        append_log(a.log, log_rows)
    print(json.dumps({"ok": True, "query": a.query, "count": len(out), "results": out}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
