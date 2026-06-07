"""
Interactive labeling tool for notes classification.

Reads from notes_to_label.csv, writes to labeled_notes.csv.
Resume-safe: skips already-labeled rows on restart.

Input conventions:
  Enter          — skip note
  1              — pick category #1 from list
  1/costco       — pick category #1 as base, append "/costco"
  grocery        — new category (saved as lowercase)
"""

import csv
import os

INPUT_FILE = "notes_to_label.csv"
OUTPUT_FILE = "labeled_notes.csv"


def load_already_labeled() -> set[str]:
    if not os.path.exists(OUTPUT_FILE):
        return set()
    with open(OUTPUT_FILE, newline="", encoding="utf-8") as f:
        return {row["id"] for row in csv.DictReader(f)}


def load_existing_categories() -> list[str]:
    if not os.path.exists(OUTPUT_FILE):
        return []
    seen, seen_set = [], set()
    with open(OUTPUT_FILE, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            base = row["classification"].split("/")[0]
            if base and base not in seen_set:
                seen.append(base)
                seen_set.add(base)
    return seen


def parse_input(raw: str, categories: list[str]) -> tuple[str | None, bool]:
    """Returns (label, is_valid). label=None means skip. is_valid=False means re-prompt."""
    raw = raw.strip().lower()
    if not raw:
        return None, True  # skip

    parts = raw.split("/", 1)
    try:
        idx = int(parts[0]) - 1
        if idx < 0 or idx >= len(categories):
            print(f"  Invalid number. Pick 1–{len(categories)} or type a new category.")
            return None, False  # re-prompt
        base = categories[idx]
        label = f"{base}/{parts[1]}" if len(parts) > 1 else base
        return label, True
    except ValueError:
        return raw, True  # free text new category


def show_categories(categories: list[str]) -> None:
    if not categories:
        print("  (none yet — type a new one)")
    else:
        for i, cat in enumerate(categories, 1):
            print(f"  {i}. {cat}")


def main():
    already_labeled = load_already_labeled()
    categories = load_existing_categories()

    with open(INPUT_FILE, newline="", encoding="utf-8") as f:
        rows = [
            row for row in csv.DictReader(f)
            if row["id"] not in already_labeled and row["excerpt"].strip()
        ]

    if not rows:
        print("All notes already labeled.")
        return

    write_header = not os.path.exists(OUTPUT_FILE) or os.path.getsize(OUTPUT_FILE) == 0
    out_f = open(OUTPUT_FILE, "a", newline="", encoding="utf-8")
    writer = csv.writer(out_f)
    if write_header:
        writer.writerow(["id", "text", "classification"])

    print(f"\n{len(rows)} notes to label. Press Enter to skip, Ctrl+C to stop.\n")

    try:
        for i, row in enumerate(rows, 1):
            print(f"\n[{i}/{len(rows)}] {'─' * 50}")
            print(f"Title   : {row['title']}")
            print(f"Content : {row['excerpt']}\n")
            show_categories(categories)
            print()

            while True:
                raw = input("Label: ")
                label, valid = parse_input(raw, categories)

                if not valid:
                    continue
                if label is None:
                    print("  Skipped.")
                    break

                base = label.split("/")[0]
                if base not in categories:
                    categories.append(base)
                    print(f"  New category: '{base}'")

                writer.writerow([row["id"], row["excerpt"], label])
                out_f.flush()
                print(f"  Saved: '{label}'")
                break

    except KeyboardInterrupt:
        print("\n\nStopped. Progress saved.")
    finally:
        out_f.close()

    print(f"\nDone. Labeled notes in {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
```
