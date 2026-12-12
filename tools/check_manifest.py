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
files = sum(len(fs) for _, _, fs in os.walk(root))
big = [p for p, (s, _) in man.items() if s > 25 * 1024 * 1024]
print(f"bundles {len(man)} files {files} oversize {len(big)} bad {bad}")
sys.exit(1 if bad or big or files > 19500 else 0)
