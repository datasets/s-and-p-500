"""Download Robert Shiller's current ie_data.xls to archive/shiller.xls.

Shiller's Yale page now points to shillerdata.com, which links the Excel file
on a CDN with a version query string that changes on each update. So read the
page each run and follow the link it gives, instead of pinning a URL.
"""

import re
import sys
import urllib.request
from pathlib import Path

PAGE = "https://shillerdata.com/"
OUT = Path(__file__).resolve().parent.parent / "archive" / "shiller.xls"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; datahub.io core datasets)"}
XLS_MAGIC = bytes.fromhex("D0CF11E0A1B11AE1")  # legacy Excel (OLE2) signature


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read()


def find_xls_url(html: str) -> str:
    links = re.findall(r'(?:https?:)?//[^"\'\s>]+/ie_data\.xls[^"\'\s>]*', html)
    if not links:
        sys.exit(f"No ie_data.xls link found on {PAGE}; the page has changed")
    url = links[0]
    return "https:" + url if url.startswith("//") else url


def main() -> None:
    url = find_xls_url(get(PAGE).decode("utf-8", errors="replace"))
    print(f"Downloading {url}")
    payload = get(url)
    if not payload.startswith(XLS_MAGIC):
        sys.exit("Downloaded file is not an .xls workbook")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(payload)
    print(f"Saved {len(payload):,} bytes to {OUT}")


if __name__ == "__main__":
    main()
