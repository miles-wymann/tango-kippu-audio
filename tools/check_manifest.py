"""Fails if a bundle named in public/index/manifest.json is missing, has the wrong size,
or if an index row points past its bundle. Also checks the 20,000-file and 25 MiB limits."""
import json, os, sys
root = "public"
man = json.load(open(f"{root}/index/manifest.json"))
bad = 0
for p, (size, _sha) in man.items():
    f = os.path.join(root, p)
    if not os.path.exists(f) or os.path.getsize(f) != size:
        print("BAD bundle", p); bad += 1
for lv in range(1, 6):
    for r in json.load(open(f"{root}/index/n{lv}.json")):
        if r["b"] not in man or r["o"] + r["n"] > man[r["b"]][0]:
            print("BAD row", r["id"]); bad += 1
words = 0   # Run 4: word library, index/words.json rows (b, o, n, t, w, r) must point inside a w/ bundle
for r in json.load(open(f"{root}/index/words.json")):
    words += 1
    if not (r["b"].startswith("w/") and r["b"] in man and r["o"] + r["n"] <= man[r["b"]][0] and r.get("w") and r.get("r") and r["id"].endswith(tuple(f":w{k}" for k in ("", 2, 3, 4)))):
        print("BAD word row", r.get("id")); bad += 1
hub = 0
for lv in range(1, 6):   # CR253: hub shards; every deck row (has b) must point inside an existing bundle, every row needs h, a, ja, lv
    for r in json.load(open(f"{root}/hub/n{lv}.json")):
        hub += 1
        if not (r.get("h") and r.get("a") and r.get("ja") and r.get("lv") == lv):
            print("BAD hub row", r.get("h")); bad += 1
        elif "b" in r and (r["b"] not in man or r["o"] + r["n"] > man[r["b"]][0] or not r["a"].startswith("deck:")):
            print("BAD hub deck row", r["h"]); bad += 1
        elif "b" not in r and not r["a"].startswith("podcast:"):
            print("BAD hub row (no bundle, not podcast)", r["h"]); bad += 1
files = sum(len(fs) for _, _, fs in os.walk(root))
big = [p for p, (s, _) in man.items() if s > 25 * 1024 * 1024]
print(f"word rows {words} hub rows {hub} bundles {len(man)} files {files} oversize {len(big)} bad {bad}")
sys.exit(1 if bad or big or files > 19500 else 0)
