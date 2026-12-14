import json
import os
import pathlib
import urllib.request

# 1. Check any non-system open-source fonts already installed on machine
user_fonts_dir = pathlib.Path(os.environ["LOCALAPPDATA"]) / "Microsoft/Windows/Fonts"
if user_fonts_dir.exists():
    print("=== Local User Fonts ===")
    for f in sorted(user_fonts_dir.glob("*.*")):
        print(f"  {f.name} ({f.stat().st_size} bytes)")

# 2. Query official GitHub releases for SIL OFL 1.1 open-source Chinese fonts
repos = [
    "lxgw/LxgwMarkerGothic",
    "lxgw/kose-font",
    "CyanoHao/Resource-Han-Rounded",
    "Warren2060/Chill-Round-Gothic",
    "adobe-fonts/source-han-sans",
    "be5invis/Sarasa-Gothic",
]
for repo in repos:
    try:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{repo}/releases/latest",
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=15) as r:
            d = json.loads(r.read().decode())
            tag = d.get("tag_name")
            print(f"\n=== {repo} ({tag}) ===")
            for a in d.get("assets", [])[:15]:
                print(f"  {a['name']:45s} {a['size']:10d}  {a['browser_download_url']}")
    except Exception as e:
        print(f"\n=== {repo} ERR: {e} ===")
