"""Tell IndexNow (Bing, Yandex, Seznam, Naver...) about new or changed pages on subdar.app.

Usage, after a deploy is live:
  python3 tools/indexnow.py                      # every URL in sitemap.xml
  python3 tools/indexnow.py /guides/cancel/netflix https://subdar.app/support   # just these
  python3 tools/indexnow.py --git OLD_SHA NEW_SHA   # pages whose .html changed between two commits
                                                  # (the GitHub Action uses this after each Pages deploy)

The key is the <32 hex>.txt file at the site root, which must be live at https://subdar.app/<key>.txt.
"""
import json, pathlib, re, subprocess, sys

SITE = pathlib.Path(__file__).resolve().parents[1]
HOST = "subdar.app"
BASE = f"https://{HOST}"
SKIP = re.compile(r"(^|/)(404|google[0-9a-f]+)\.html$")


def url_for(path):
    """index.html -> /, guides/index.html -> /guides/, support.html -> /support; None for non-pages."""
    if not path.endswith(".html") or SKIP.search(path):
        return None
    path = path[:-5]
    if path == "index" or path.endswith("/index"):
        path = path[:-5]
    return f"{BASE}/{path}"


def changed_urls(old, new):
    # --no-renames: a moved page reports its old URL (now gone) and its new one
    names = subprocess.run(["git", "diff", "--name-only", "--no-renames", old, new], cwd=SITE,
                           capture_output=True, text=True, check=True).stdout.split()
    return sorted({u for u in map(url_for, names) if u})


def main():
    keys = [p.stem for p in SITE.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
    assert len(keys) == 1, f"expected one IndexNow key file, found {keys}"
    key = keys[0]
    args = sys.argv[1:]
    if args[:1] == ["--git"]:
        urls = changed_urls(args[1], args[2])
        if not urls:
            print("no page changes, nothing to submit")
            return
    elif args:
        urls = [u if u.startswith("http") else BASE + u for u in args]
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


def _selfcheck():
    assert url_for("index.html") == BASE + "/"
    assert url_for("guides/index.html") == BASE + "/guides/"
    assert url_for("guides/cancel/netflix.html") == BASE + "/guides/cancel/netflix"
    assert url_for("support.html") == BASE + "/support"
    assert url_for("404.html") is None and url_for("google9c300da601acdf30.html") is None
    assert url_for("style.css") is None and url_for("tools/indexnow.py") is None


if __name__ == "__main__":
    _selfcheck()
    main()
