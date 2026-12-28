"""Builds web-ready media for the music portfolio from docs/fotos + docs/videos.

- Photos: resized, re-encoded (strips EXIF/GPS), plus thumbnails.
- Videos: 25 s highlight clip (loudest stretch, ignoring the very start/end),
  480p H.264 + AAC, metadata stripped, plus a poster frame.
- Featured: full-length 720p + an 8 s muted loop for the page hero.
- Writes js/music-data.js.
"""
import json, os, re, subprocess, sys, array, math
from concurrent.futures import ThreadPoolExecutor

import cv2
import imageio_ffmpeg

sys.path.insert(0, os.path.dirname(__file__))
from manifest import ARRANGEMENT, BEST, EVENTS, FEATURED, GROUPS, ROTATE_CCW, SPOTLIGHT

REPO = sys.argv[1]
SRC = os.path.join(REPO, "docs")
OUT = os.path.join(REPO, "media", "music")
FF = imageio_ffmpeg.get_ffmpeg_exe()
CLIP = 25
FORCE = "--force" in sys.argv

for d in ("photos", "thumbs", "clips", "posters", "featured"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)


def num(f):
    m = re.search(r"IMG_(\d+)", f)
    return m.group(1) if m else re.sub(r"[^a-z0-9]+", "-", os.path.splitext(f)[0].lower()).strip("-")


def is_video(f):
    return f.lower().endswith((".mp4", ".mov"))


def run(args):
    r = subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-y", *args], capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode(errors="replace")[-800:])
    return r


def duration(path):
    c = cv2.VideoCapture(path)
    return c.get(cv2.CAP_PROP_FRAME_COUNT) / (c.get(cv2.CAP_PROP_FPS) or 30)


def loudest_start(path, dur, length):
    """Start time of the loudest `length`-second window inside [6%, 90%] of the video."""
    if dur <= length + 2:
        return 0.0
    r = subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-i", path, "-vn", "-ac", "1",
                        "-ar", "4000", "-f", "s16le", "-"], capture_output=True)
    a = array.array("h", r.stdout)
    step = 2000  # 0.5 s blocks
    rms = [math.sqrt(sum(x * x for x in a[i:i + step]) / step) for i in range(0, len(a) - step, step)]
    if not rms:
        return max(0.0, dur / 2 - length / 2)
    win = int(length * 2)
    lo, hi = int(len(rms) * 0.06), int(len(rms) * 0.90) - win
    if hi <= lo:
        lo, hi = 0, max(0, len(rms) - win)
    best, best_i, cur = -1, lo, sum(rms[lo:lo + win])
    for i in range(lo, hi + 1):
        if i > lo:
            cur += rms[i + win - 1] - rms[i - 1]
        if cur > best:
            best, best_i = cur, i
    return best_i / 2


def vf(name, short_side):
    parts = []
    if name in ROTATE_CCW:
        parts.append("transpose=2")
    parts.append(f"scale='if(gt(iw,ih),-2,{short_side})':'if(gt(iw,ih),{short_side},-2)'")
    return ",".join(parts)


def poster(path, t, name, dest, width=720):
    c = cv2.VideoCapture(path)
    c.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, im = c.read()
    if not ok:
        return
    if name in ROTATE_CCW:
        im = cv2.rotate(im, cv2.ROTATE_90_COUNTERCLOCKWISE)
    h, w = im.shape[:2]
    s = width / max(w, h) if max(w, h) > width else 1
    im = cv2.resize(im, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    cv2.imwrite(dest, im, [cv2.IMWRITE_JPEG_QUALITY, 78, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])
    return im.shape[1], im.shape[0]


def do_video(name, slug, opts):
    src = os.path.join(SRC, "videos", name)
    clip = os.path.join(OUT, "clips", slug + ".mp4")
    post = os.path.join(OUT, "posters", slug + ".jpg")
    meta = os.path.join(OUT, "clips", slug + ".json")
    dur = duration(src)
    length = dur if opts.get("full") else min(opts.get("length", CLIP), dur)
    if opts.get("full"):
        start = 0.0
    elif "start" in opts:
        start = min(float(opts["start"]), max(0.0, dur - length))
    elif os.path.exists(meta) and os.path.exists(clip) and not FORCE:
        start = json.load(open(meta))["start"]
    else:
        start = loudest_start(src, dur, CLIP)
    old = json.load(open(meta)) if os.path.exists(meta) else None
    if FORCE or not os.path.exists(clip) or (old and (abs(old["start"] - start) > 0.5 or abs(old.get("length", CLIP) - length) > 0.5)):
        run(["-ss", f"{start:.2f}", "-i", src, "-t", f"{length:.2f}", "-map_metadata", "-1",
             "-vf", vf(name, opts.get("height", 480)), "-c:v", "libx264", "-preset", "medium", "-crf", "28" if "height" not in opts else "24",
             "-profile:v", "main", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "96k", "-ac", "2", "-movflags", "+faststart", clip])
    json.dump({"start": start, "length": length}, open(meta, "w"))
    wh = poster(src, start + length / 2, name, post)
    return {"start": round(start, 1), "length": round(length, 1), "full": round(dur), "w": wh[0], "h": wh[1]}


def do_photo(name, slug):
    im = cv2.imread(os.path.join(SRC, "fotos", name))  # applies EXIF orientation
    h, w = im.shape[:2]
    out = {}
    for d, size, q in (("photos", 1600, 82), ("thumbs", 720, 76)):
        s = size / max(w, h) if max(w, h) > size else 1
        r = cv2.resize(im, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
        cv2.imwrite(os.path.join(OUT, d, slug + ".jpg"), r,
                    [cv2.IMWRITE_JPEG_QUALITY, q, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])
        if d == "thumbs":
            out = {"w": r.shape[1], "h": r.shape[0]}
    return out


def do_featured():
    name = FEATURED["file"]
    src = os.path.join(SRC, "videos", name)
    full = os.path.join(OUT, "featured", "frevo.mp4")
    loop = os.path.join(OUT, "featured", "frevo-loop.mp4")
    dur = duration(src)
    if FORCE or not os.path.exists(full):
        run(["-i", src, "-map_metadata", "-1", "-vf", vf(name, 720), "-c:v", "libx264",
             "-preset", "slow", "-crf", "23", "-profile:v", "high", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", full])
    start = loudest_start(src, dur, 8)
    if FORCE or not os.path.exists(loop):
        run(["-ss", f"{start:.2f}", "-i", src, "-t", "8", "-map_metadata", "-1", "-an",
             "-vf", vf(name, 720), "-c:v", "libx264", "-preset", "slow", "-crf", "26",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", loop])
    wh = poster(src, start + 3, name, os.path.join(OUT, "featured", "frevo.jpg"), 1280)
    return {"full": round(dur), "w": wh[0], "h": wh[1]}


def do_spotlight():
    name = SPOTLIGHT["file"]
    src = os.path.join(SRC, "videos", name)
    full = os.path.join(OUT, "featured", "orchestra.mp4")
    vfc = f"crop={SPOTLIGHT['crop']}" if SPOTLIGHT.get("crop") else vf(name, 720)
    if FORCE or not os.path.exists(full):
        run(["-i", src, "-map_metadata", "-1", "-vf", vfc, "-c:v", "libx264", "-preset", "slow",
             "-crf", "25", "-profile:v", "high", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", full])
    c = cv2.VideoCapture(full)
    c.set(cv2.CAP_PROP_POS_MSEC, 225000)
    ok, im = c.read()
    cv2.imwrite(os.path.join(OUT, "featured", "orchestra.jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 82])
    return {"full": round(duration(full)), "w": im.shape[1], "h": im.shape[0]}


def do_arrangement():
    name = ARRANGEMENT["file"]
    src = os.path.join(SRC, "videos", name)
    full = os.path.join(OUT, "featured", "arrangement.mp4")
    dur = duration(src)
    if FORCE or not os.path.exists(full):
        run(["-i", src, "-map_metadata", "-1", "-vf", vf(name, 720), "-c:v", "libx264",
             "-preset", "slow", "-crf", "25", "-profile:v", "high", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", full])
    wh = poster(src, 60, name, os.path.join(OUT, "featured", "arrangement.jpg"), 1280)
    return {"full": round(dur), "w": wh[0], "h": wh[1]}


jobs = []
def iter_items(ev):
    for it in ev["items"]:
        f, cap, *rest = it
        yield f, cap, (rest[0] if rest else {})


for ev in EVENTS:
    for f, cap, opts in iter_items(ev):
        slug = f"{ev['date']}-{num(f)}{opts.get('part', '')}"
        jobs.append((f, slug, opts))

results = {}


def work(job):
    f, slug, opts = job
    if f in (FEATURED["file"], SPOTLIGHT["file"], ARRANGEMENT["file"]):
        return f, None
    r = do_video(f, slug, opts) if is_video(f) else do_photo(f, slug)
    print("done", f, flush=True)
    return f, r


with ThreadPoolExecutor(max_workers=4) as ex:
    fut_feat = ex.submit(do_featured)
    fut_spot = ex.submit(do_spotlight)
    fut_arr = ex.submit(do_arrangement)
    for (f, slug, _), (_, r) in zip(jobs, ex.map(work, jobs)):
        results[slug] = r
    feat = fut_feat.result()
    spot = fut_spot.result()
    arr = fut_arr.result()
print("featured done", feat, flush=True)

# ---------- js/music-data.js ----------
rel = "media/music/"
events = []
for ev in EVENTS:
    items = []
    for f, cap, opts in iter_items(ev):
        slug = f"{ev['date']}-{num(f)}{opts.get('part', '')}"
        if f == FEATURED["file"]:
            items.append({"type": "video", "src": rel + "featured/frevo.mp4", "poster": rel + "featured/frevo.jpg",
                          "caption": cap, "w": feat["w"], "h": feat["h"], "featured": True})
        elif f == SPOTLIGHT["file"]:
            items.append({"type": "video", "src": rel + "featured/orchestra.mp4", "poster": rel + "featured/orchestra.jpg",
                          "caption": cap, "w": spot["w"], "h": spot["h"], "featured": True})
        elif f == ARRANGEMENT["file"]:
            items.append({"type": "video", "src": rel + "featured/arrangement.mp4", "poster": rel + "featured/arrangement.jpg",
                          "caption": cap, "w": arr["w"], "h": arr["h"], "featured": True})
        elif is_video(f):
            r = results[slug]
            items.append({"type": "video", "src": rel + f"clips/{slug}.mp4", "poster": rel + f"posters/{slug}.jpg",
                          "caption": cap, "w": r["w"], "h": r["h"],
                          **({"clip": True} if r["full"] > r["length"] + 1 else {})})
        else:
            r = results[slug]
            items.append({"type": "photo", "src": rel + f"photos/{slug}.jpg", "thumb": rel + f"thumbs/{slug}.jpg",
                          "caption": cap, "w": r["w"], "h": r["h"]})
    events.append({"date": ev["date"], "group": ev["group"], "title": ev["title"], "text": ev["text"], "items": items})

# Best moments point at timeline items (same video, same poster)
src_of = {f: it["src"] for ev, out in zip(EVENTS, events) for (f, _, _), it in zip(iter_items(ev), out["items"])}
best = [{k: b[k] for k in ("title", "work", "role", "text")} | {"src": src_of[b["file"]]} for b in BEST]

data = {
    "groups": GROUPS,
    "best": best,
    "featured": {
        "title": FEATURED["title"], "work": FEATURED["work"], "instrument": FEATURED["instrument"],
        "date": FEATURED["date"], "group": FEATURED["group"], "text": FEATURED["text"],
        "src": rel + "featured/frevo.mp4", "loop": rel + "featured/frevo-loop.mp4",
        "poster": rel + "featured/frevo.jpg", "w": feat["w"], "h": feat["h"],
    },
    "spotlight": {k: SPOTLIGHT[k] for k in ("eyebrow", "title", "work", "date", "group", "text")} | {
        "src": rel + "featured/orchestra.mp4", "poster": rel + "featured/orchestra.jpg",
        "w": spot["w"], "h": spot["h"], "duration": spot["full"],
    },
    "arrangement": {k: ARRANGEMENT[k] for k in ("title", "work", "date", "group", "text")} | {
        "parts": [{"part": a, "role": b} for a, b in ARRANGEMENT["parts"]],
        "src": rel + "featured/arrangement.mp4", "poster": rel + "featured/arrangement.jpg",
        "w": arr["w"], "h": arr["h"], "duration": arr["full"],
    },
    "events": events,
}

# Remove media of items that are no longer in the manifest
keep = {slug for _, slug, _ in jobs}
for d in ("photos", "thumbs", "clips", "posters"):
    for fn in os.listdir(os.path.join(OUT, d)):
        if os.path.splitext(fn)[0] not in keep:
            os.remove(os.path.join(OUT, d, fn))
            print("removed", d + "/" + fn)

header = """// =====================================================================
//  MUSIC PORTFOLIO DATA (gerado a partir das fotos/vídeos em docs/)
//  Each event = one performance. Each item = one photo or video.
//  Edit captions / texts freely: the page reads everything from here.
// =====================================================================
"""
js = header + "window.MUSIC = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
with open(os.path.join(REPO, "js", "music-data.js"), "w", encoding="utf-8") as fh:
    fh.write(js)
print("wrote js/music-data.js:", len(events), "events,", sum(len(e["items"]) for e in events), "items")
