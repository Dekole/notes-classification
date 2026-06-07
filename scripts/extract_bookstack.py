"""
Extract pages from BookStack and write to a CSV for manual labeling.

Usage:
    export BOOKSTACK_TOKEN_ID=your_token_id
    export BOOKSTACK_TOKEN_SECRET=your_token_secret
    ../.venv/bin/python extract_bookstack.py

Output: notes_to_label.csv with columns: id, book, title, excerpt, label
Fill in the 'label' column manually before using as a test dataset.
"""

import csv
import os
import re
import time
import httpx

BOOKSTACK_URL = "http://192.168.1.132:6875"
OUTPUT_FILE = "notes_to_label.csv"
EXCERPT_LENGTH = 400


def get_headers() -> dict:
    token_id = os.environ.get("BOOKSTACK_TOKEN_ID")
    token_secret = os.environ.get("BOOKSTACK_TOKEN_SECRET")
    if not token_id or not token_secret:
        raise SystemExit("Set BOOKSTACK_TOKEN_ID and BOOKSTACK_TOKEN_SECRET env vars first.")
    return {"Authorization": f"Token {token_id}:{token_secret}"}


def fetch_all_pages(headers: dict) -> list[dict]:
    pages = []
    current_page = 1
    while True:
        r = httpx.get(
            f"{BOOKSTACK_URL}/api/pages",
            headers=headers,
            params={"count": 100, "page": current_page},
        )
        r.raise_for_status()
        data = r.json()
        pages.extend(data["data"])
        print(f"Fetched {len(pages)} / {data['total']} pages...")
        if len(pages) >= data["total"]:
            break
        current_page += 1
    return pages


def fetch_page_detail(page_id: int, headers: dict) -> dict:
    r = httpx.get(f"{BOOKSTACK_URL}/api/pages/{page_id}", headers=headers)
    r.raise_for_status()
    return r.json()


def extract_text(detail: dict) -> str:
    # try plain text first, fall back to stripping HTML, then markdown
    text = (detail.get("text") or "").strip()
    if not text:
        html = (detail.get("html") or "").strip()
        text = re.sub(r"<[^>]+>", " ", html)
        text = re.sub(r"\s+", " ", text).strip()
    if not text:
        text = (detail.get("markdown") or "").strip()
    return text


def main():
    headers = get_headers()
    pages = fetch_all_pages(headers)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "book", "title", "excerpt", "label"])

        for i, page in enumerate(pages, 1):
            print(f"Fetching detail {i}/{len(pages)}: {page['name']}")
            detail = fetch_page_detail(page["id"], headers)
            time.sleep(0.5)
            text = extract_text(detail)
            excerpt = text[:EXCERPT_LENGTH].replace("\n", " ")
            writer.writerow([
                page["id"],
                page.get("book_id", ""),
                page["name"],
                excerpt,
                "",  # label — fill in manually
            ])

    print(f"\nDone. {len(pages)} pages written to {OUTPUT_FILE}")
    print("Open the CSV in a spreadsheet and fill in the 'label' column.")


if __name__ == "__main__":
    main()
