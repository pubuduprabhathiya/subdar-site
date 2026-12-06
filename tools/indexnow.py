"""Tell IndexNow (Bing, Yandex, Seznam, Naver...) about new or changed pages on subdar.app.

Usage, after a deploy is live:
  python3 tools/indexnow.py                      # every URL in sitemap.xml
  python3 tools/indexnow.py /guides/cancel/netflix https://subdar.app/support   # just these

The key is the <32 hex>.txt file at the site root, which must be live at https://subdar.app/<key>.txt.
"""
import json, pathlib, re, sys, urllib.error, urllib.request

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
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(r.status, f"submitted {len(urls[:10000])} URLs")  # 200 = accepted, 202 = key check pending
    except urllib.error.HTTPError as e:
        print(e.code, e.read().decode()[:300])  # 403 key not found, 422 URL not on host, 429 too many requests
        sys.exit(1)


if __name__ == "__main__":
    main()
