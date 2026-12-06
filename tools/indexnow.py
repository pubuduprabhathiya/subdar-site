"""Tell IndexNow (Bing, Yandex, Seznam, Naver...) about new or changed pages on subdar.app.

Usage, after a deploy is live:
  python3 tools/indexnow.py                      # every URL in sitemap.xml
  python3 tools/indexnow.py /guides/cancel/netflix https://subdar.app/support   # just these

The key is the <32 hex>.txt file at the site root, which must be live at https://subdar.app/<key>.txt.
"""
import json, pathlib, re, subprocess, sys

SITE = pathlib.Path(__file__).resolve().parents[1]
HOST = "subdar.app"
BASE = f"https://{HOST}"


def main():
    keys = [p.stem for p in SITE.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
    assert len(keys) == 1, f"expected one IndexNow key file, found {keys}"
    key = keys[0]
    if sys.argv[1:]:
        urls = [u if u.startswith("http") else BASE + u for u in sys.argv[1:]]
    else:
        urls = re.findall(r"<loc>(.*?)</loc>", (SITE / "sitemap.xml").read_text())
    assert urls and all(u.startswith(BASE + "/") for u in urls), "URLs must be on " + BASE
    body = json.dumps({"host": HOST, "key": key, "keyLocation": f"{BASE}/{key}.txt", "urlList": urls[:10000]}).encode()
    # curl, not urllib: python.org builds on macOS ship without CA certificates
    out = subprocess.run(["curl", "-sS", "-o", "/dev/stderr", "-w", "%{http_code}", "-X", "POST",
                          "-H", "Content-Type: application/json; charset=utf-8", "--data-binary", "@-",
                          "https://api.indexnow.org/indexnow"], input=body, capture_output=True, timeout=60)
    code = out.stdout.decode()
    print(code, f"submitted {len(urls[:10000])} URLs", out.stderr.decode()[:300])
    if code not in ("200", "202"):  # 200 accepted, 202 key check pending; 403 key not found, 422 wrong host, 429 too many
        sys.exit(1)

if __name__ == "__main__":
    main()
