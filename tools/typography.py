"""Typographic quotes for page text: ' -> ’ and "x" -> “x”, in text nodes only.

Tags, attributes, <script>, <style>, <code> and <pre> are left alone, so URLs and JSON-LD never change.
Usage: python3 tools/typography.py file.html ...   (rewrites the files in place)
"""
import re, sys

SKIP = re.compile(r"(<(script|style|code|pre)\b.*?</\2>)", re.S | re.I)


def smart(text):
    text = text.replace("&#x27;", "'").replace("&#39;", "'").replace("&quot;", '"')
    text = re.sub(r"(?<=\w)'(?=\w)", "’", text)            # don't, it's, PayPal's
    text = re.sub(r"(?<=[\w.,!?])'", "’", text)             # services', closing single quote
    text = re.sub(r"'(?=\w)", "‘", text)                    # opening single quote
    text = re.sub(r'(^|[\s(\[>—])"(?=\S)', r"\1“", text)    # opening double quote
    text = text.replace('"', "”")                           # whatever is left closes
    return text


def smart_html(page):
    out = []
    for i, part in enumerate(SKIP.split(page)):
        if i % 3 == 2:  # the tag-name capture group from SKIP.split
            continue
        if SKIP.fullmatch(part or ""):
            out.append(part)
            continue
        # outside tags only: text between > and <
        out.append(re.sub(r">([^<]+)<", lambda m: ">" + smart(m.group(1)) + "<", part))
    return "".join(out)


def _selfcheck():
    assert smart("don't") == "don’t"
    assert smart('a "Still using it?" check') == "a “Still using it?” check"
    assert smart("services' pages") == "services’ pages"
    assert smart("&#x27;quoted&#x27; word") == "‘quoted’ word"
    page = '<a href="/x?a=\'b\'">it\'s</a><script>{"k": "it\'s"}</script>'
    assert smart_html(page) == '<a href="/x?a=\'b\'">it’s</a><script>{"k": "it\'s"}</script>'


if __name__ == "__main__":
    _selfcheck()
    for f in sys.argv[1:]:
        src = open(f, encoding="utf-8").read()
        new = smart_html(src)
        if new != src:
            open(f, "w", encoding="utf-8").write(new)
            print("updated", f)
