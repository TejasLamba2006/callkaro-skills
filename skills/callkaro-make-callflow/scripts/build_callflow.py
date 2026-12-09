"""Build a self-contained, CallKaro-branded call-flow HTML page from a flow JSON.

usage:
  python -I build_callflow.py flow.json out.html [--site https://client.com] [--logo URL_or_file] [--no-fetch]
  python -I build_callflow.py --selftest

Checks ids, edge targets and types, then inlines the JSON into template.html.
The CallKaro logo comes from callkaro-logo.png beside this script. The client
logo comes from --logo / meta.logoUrl, else it is discovered on --site /
meta.site (apple-touch-icon, then the largest <link rel=icon>, then
/favicon.ico). Both are embedded as data URIs, so the page works offline.
No logo found: a letter badge. Stdlib only.
"""
import argparse
import base64
import json
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

HERE = Path(__file__).parent
TEMPLATE = HERE / "template.html"
CK_LOGO = HERE / "callkaro-logo.png"
TYPES = {"end", "stage", "decision", "action", "say"}
UA = "Mozilla/5.0 (callflow-builder)"
SIGS = {b"\x89PNG": "image/png", b"\xff\xd8\xff": "image/jpeg", b"GIF8": "image/gif",
        b"RIFF": "image/webp", b"\x00\x00\x01\x00": "image/x-icon"}
MAX = 400_000  # ponytail: hard cap on an embedded logo; resize first if big logos matter


def check(flow):
    errs = []
    nodes = flow.get("nodes") or []
    if not nodes:
        errs.append("nodes: empty")
    ids = [n.get("id") for n in nodes]
    card_ids = [c.get("id") for s in flow.get("sections", []) for c in s.get("cards", [])]
    seen = set()
    for i in ids + card_ids:
        if not i:
            errs.append("a node or card has no id")
        elif i in seen:
            errs.append(f"duplicate id {i}")
        seen.add(i)
    known = set(ids)
    for n in nodes:
        if n.get("type") not in TYPES:
            errs.append(f"{n.get('id')}: type {n.get('type')!r} not in {sorted(TYPES)}")
        if not n.get("label"):
            errs.append(f"{n.get('id')}: no label")
        for e in n.get("next", []):
            if e.get("to") not in known:
                errs.append(f"{n.get('id')}: next.to {e.get('to')!r} is not a node id")
        if n.get("global") and n.get("next"):
            errs.append(f"{n.get('id')}: a global node has no outgoing edges")
    for s in flow.get("sections", []):
        if not s.get("id") or not s.get("title"):
            errs.append("a section needs id and title")
        for c in s.get("cards", []):
            if c.get("type", "say") not in TYPES:
                errs.append(f"{c.get('id')}: type {c.get('type')!r} not in {sorted(TYPES)}")
            if not c.get("title"):
                errs.append(f"{c.get('id')}: no title")
    return errs


class Icons(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        rel = (a.get("rel") or "").lower()
        href = a.get("href")
        if tag == "link" and "icon" in rel and href:
            size = max((int(x) for x in re.findall(r"(\d+)x\d+", a.get("sizes") or "")), default=0)
            # apple-touch-icon first, then the largest declared size; an svg counts as large
            self.found.append(((2 if "apple-touch-icon" in rel else 1, size or (512 if href.endswith(".svg") else 0)), href))


def get(url, limit=MAX + 1):
    if urlparse(url).scheme not in ("http", "https"):
        raise ValueError("only http(s)")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=10) as r:
        return r.read(limit), r.headers.get_content_type()


def sniff(data, ctype=""):
    if data.lstrip()[:5] in (b"<?xml", b"<svg ") or b"<svg" in data[:300]:
        return "image/svg+xml"
    for sig, t in SIGS.items():
        if data.startswith(sig):
            return t
    return ctype if ctype.startswith("image/") and ctype != "image/svg+xml" else None


def data_uri(data, ctype=""):
    mime = sniff(data, ctype)
    if not mime or len(data) > MAX:
        return None
    if mime == "image/svg+xml":
        # ponytail: strip scripts and handlers from a fetched svg; an <img> never runs them anyway
        data = re.sub(rb"(?is)<script.*?</script>|\son\w+\s*=\s*(\"[^\"]*\"|'[^']*')", b"", data)
    return f"data:{mime};base64," + base64.b64encode(data).decode()


def client_logo(site=None, logo=None):
    """Data URI for the client logo, or None. Never raises: a missing logo must not block a build."""
    try:
        if logo and Path(logo).is_file():
            return data_uri(Path(logo).read_bytes())
        if logo:
            urls = [logo]
        elif site:
            html, _ = get(site, 2_000_000)
            p = Icons()
            p.feed(html.decode("utf-8", "replace"))
            urls = [urljoin(site, h) for _, h in sorted(p.found, reverse=True)] + [urljoin(site, "/favicon.ico")]
        else:
            return None
        for u in urls:
            try:
                uri = data_uri(*get(u))
            except Exception:
                continue
            if uri:
                return uri
    except Exception as e:
        print(f"client logo: none ({e.__class__.__name__}: {e})", file=sys.stderr)
    return None


def build(flow, logo_uri=None):
    if logo_uri:
        flow.setdefault("meta", {})["logoImg"] = logo_uri
    # escaping "<" keeps "</script>" out of the JSON island
    data = json.dumps(flow, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    ck = data_uri(CK_LOGO.read_bytes())
    assert ck, f"{CK_LOGO} is not a usable image"
    html = TEMPLATE.read_text(encoding="utf-8")
    return html.replace("__CK_LOGO__", ck, 1).replace("__FLOW_JSON__", data, 1)


def selftest():
    ok = {"meta": {"title": "T"}, "nodes": [
        {"id": "A", "type": "stage", "label": "a", "script": "hi <name> </script>", "next": [{"to": "B", "label": "YES"}]},
        {"id": "B", "type": "end", "label": "b", "ends": True}],
        "sections": [{"id": "s", "title": "S", "cards": [{"id": "C1", "title": "c"}]}]}
    assert check(ok) == [], check(ok)
    html = build(ok)
    assert "__FLOW_JSON__" not in html and "__CK_LOGO__" not in html
    assert "\\u003c/script>" in html and 'src="data:image/png;base64,' in html
    bad = {"nodes": [{"id": "A", "type": "x", "label": "a", "next": [{"to": "Z"}]}, {"id": "A", "type": "say", "label": "b"}]}
    errs = check(bad)
    assert any("duplicate id A" in e for e in errs) and any("'Z'" in e for e in errs) and any("'x'" in e for e in errs), errs
    png = b"\x89PNG\r\n\x1a\n" + b"0" * 20
    assert sniff(png) == "image/png" and sniff(b"<svg xmlns='x'></svg>") == "image/svg+xml"
    assert sniff(b"<html>nope</html>", "text/html") is None
    svg = data_uri(b'<svg onload="x()"><script>x()</script></svg>')
    assert svg and b"onload" not in base64.b64decode(svg.split(",")[1])
    p = Icons()
    p.feed('<link rel="icon" sizes="32x32" href="/a.png"><link rel="icon" sizes="512x512" href="/b.png">'
           '<link rel="apple-touch-icon" sizes="180x180" href="/c.png">')
    assert [h for _, h in sorted(p.found, reverse=True)] == ["/c.png", "/b.png", "/a.png"]
    tmp = Path("/tmp/_cf_logo_test.png")
    tmp.write_bytes(png)
    assert (client_logo(logo=str(tmp)) or "").startswith("data:image/png;base64,")
    assert client_logo() is None and client_logo(logo="file:///etc/passwd") is None
    assert "logoImg" in build({"nodes": []}, "data:image/png;base64,AA")
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
        sys.exit(0)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("flow")
    ap.add_argument("out")
    ap.add_argument("--site", help="client homepage to discover the logo from (else meta.site)")
    ap.add_argument("--logo", help="client logo URL or local file (else meta.logoUrl)")
    ap.add_argument("--no-fetch", action="store_true", help="skip the client logo, use the letter badge")
    a = ap.parse_args()
    flow = json.loads(Path(a.flow).read_text(encoding="utf-8"))
    errs = check(flow)
    if errs:
        sys.exit("flow.json errors:\n  " + "\n  ".join(errs))
    m = flow.get("meta", {})
    uri = None if a.no_fetch else client_logo(a.site or m.get("site"), a.logo or m.get("logoUrl"))
    Path(a.out).write_text(build(flow, uri), encoding="utf-8")
    cards = sum(len(s.get("cards", [])) for s in flow.get("sections", []))
    print(f"wrote {a.out} ({len(flow['nodes'])} nodes, {cards} cards, client logo: {'embedded' if uri else 'letter badge'})")
