#!/usr/bin/env python3
"""
Nueva Reina-Valera Académica (NRVA) - Dataset Synchronization Tool
Manages bidirectional synchronization between the monolithic NRVA.json
and the 66 individual book JSON files in the books/ directory.
"""

import sys
import os
import json
import glob
from typing import Dict, List, Any

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NRVA_JSON = os.path.join(ROOT_DIR, "NRVA.json")
BOOKS_DIR = os.path.join(ROOT_DIR, "books")
METADATA_JSON = os.path.join(ROOT_DIR, "metadata.json")

CANONICAL_ORDER = [
    "GEN", "EXO", "LEV", "NUM", "DEU", "JOS", "JDG", "RUT", "1SA", "2SA",
    "1KI", "2KI", "1CH", "2CH", "EZR", "NEH", "EST", "JOB", "PSA", "PRO",
    "ECC", "SNG", "ISA", "JER", "LAM", "EZK", "DAN", "HOS", "JOL", "AMO",
    "OBA", "JON", "MIC", "NAM", "HAB", "ZEP", "HAG", "ZEC", "MAL",
    "MAT", "MRK", "LUK", "JHN", "ACT", "ROM", "1CO", "2CO", "GAL", "EPH",
    "PHP", "COL", "1TH", "2TH", "1TI", "2TI", "TIT", "PHM", "HEB", "JAS",
    "1PE", "2PE", "1JN", "2JN", "3JN", "JUD", "REV"
]


def clean_verse(verse_data: Dict[str, Any]) -> Dict[str, Any]:
    """Removes empty 'notas' arrays to keep JSON files clean and lightweight."""
    if "notas" in verse_data and (verse_data["notas"] is None or len(verse_data["notas"]) == 0):
        del verse_data["notas"]
    return verse_data


def clean_book(book_data: Dict[str, Any]) -> Dict[str, Any]:
    """Applies cleanliness rules to all verses in a book."""
    for ch in book_data.get("chapters", []):
        for v in ch.get("verses", []):
            clean_verse(v)
    return book_data


def split_nrva() -> None:
    """Splits NRVA.json into 66 individual JSON files inside books/ directory."""
    print("Reading NRVA.json...")
    if not os.path.exists(NRVA_JSON):
        print(f"Error: {NRVA_JSON} not found.", file=sys.stderr)
        sys.exit(1)

    with open(NRVA_JSON, "r", encoding="utf-8") as f:
        books = json.load(f)

    os.makedirs(BOOKS_DIR, exist_ok=True)

    total_verses = 0
    total_chapters = 0

    for idx, book in enumerate(books, 1):
        book = clean_book(book)
        book_id = book.get("id")

        if not book_id:
            print(f"Warning: Book at index {idx} has no 'id' field.", file=sys.stderr)
            continue

        ch_cnt = len(book.get("chapters", []))
        v_cnt = sum(len(c.get("verses", [])) for c in book.get("chapters", []))
        total_chapters += ch_cnt
        total_verses += v_cnt

        out_path = os.path.join(BOOKS_DIR, f"{book_id}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(book, f, ensure_ascii=False, indent=2)
            f.write("\n")

        print(f"  [{idx:02d}/66] Generated books/{book_id}.json ({ch_cnt} ch, {v_cnt} v)")

    # Save updated NRVA.json with 'notas' added to all verses
    with open(NRVA_JSON, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"\nSuccessfully split NRVA.json into {len(books)} files in {BOOKS_DIR}/")
    print(f"Total processed: {len(books)} books, {total_chapters} chapters, {total_verses} verses.")


def merge_books() -> None:
    """Merges all 66 individual book JSON files in books/ into NRVA.json."""
    print("Merging books/ directory into NRVA.json...")
    if not os.path.exists(BOOKS_DIR):
        print(f"Error: Directory {BOOKS_DIR} does not exist.", file=sys.stderr)
        sys.exit(1)

    merged_books = []
    book_map = {}

    # Load available book files
    for filepath in glob.glob(os.path.join(BOOKS_DIR, "*.json")):
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            data = clean_book(data)
            book_id = data.get("id")
            if book_id:
                book_map[book_id] = data

    # Reconstruct in canonical order
    for book_id in CANONICAL_ORDER:
        if book_id in book_map:
            merged_books.append(book_map[book_id])
        else:
            print(f"Warning: Canonical book {book_id} missing from books/", file=sys.stderr)

    # Any remaining non-canonical files
    for book_id, data in book_map.items():
        if book_id not in CANONICAL_ORDER:
            merged_books.append(data)

    with open(NRVA_JSON, "w", encoding="utf-8") as f:
        json.dump(merged_books, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Successfully merged {len(merged_books)} books into NRVA.json")

    # Update metadata if available
    if os.path.exists(METADATA_JSON):
        with open(METADATA_JSON, "r", encoding="utf-8") as f:
            meta = json.load(f)
        
        tot_ch = sum(len(b.get("chapters", [])) for b in merged_books)
        tot_v = sum(sum(len(c.get("verses", [])) for c in b.get("chapters", [])) for b in merged_books)
        
        if "stats" in meta:
            meta["stats"]["books"] = len(merged_books)
            meta["stats"]["chapters"] = tot_ch
            meta["stats"]["verses"] = tot_v

        with open(METADATA_JSON, "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print("Updated metadata.json stats.")


def validate_corpus() -> None:
    """Validates schema, verse counts, and optional notas structure of NRVA.json and books/."""
    print("Validating dataset integrity...")
    errors = []

    if not os.path.exists(NRVA_JSON):
        errors.append("NRVA.json is missing.")
    else:
        with open(NRVA_JSON, "r", encoding="utf-8") as f:
            books = json.load(f)

        if len(books) != 66:
            errors.append(f"NRVA.json contains {len(books)} books (expected 66).")

        tot_ch = 0
        tot_v = 0
        for b in books:
            b_id = b.get("id", "UNKNOWN")
            chapters = b.get("chapters", [])
            tot_ch += len(chapters)
            for c in chapters:
                ch_num = c.get("chapter")
                verses = c.get("verses", [])
                tot_v += len(verses)
                for v in verses:
                    v_num = v.get("verse")
                    v_txt = v.get("text")
                    v_notes = v.get("notas")
                    if not v_txt or not isinstance(v_txt, str):
                        errors.append(f"Book {b_id} {ch_num}:{v_num} missing valid text.")
                    if v_notes is not None and not isinstance(v_notes, list):
                        errors.append(f"Book {b_id} {ch_num}:{v_num} has invalid 'notas' (must be a list if present).")

        print(f"NRVA.json Check: {len(books)} books, {tot_ch} chapters, {tot_v} verses verified.")

    if not os.path.exists(BOOKS_DIR):
        errors.append("books/ directory is missing.")
    else:
        book_files = glob.glob(os.path.join(BOOKS_DIR, "*.json"))
        print(f"books/ Directory Check: Found {len(book_files)} individual files.")
        if len(book_files) != 66:
            errors.append(f"books/ directory contains {len(book_files)} files (expected 66).")

    if errors:
        print("\n❌ Validation Failed with Errors:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)
    else:
        print("\n✅ All validations passed cleanly!")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/sync_books.py [split|merge|validate]")
        sys.exit(1)

    cmd = sys.argv[1].lower()
    if cmd == "split":
        split_nrva()
    elif cmd == "merge":
        merge_books()
    elif cmd == "validate":
        validate_corpus()
    else:
        print(f"Unknown command: {cmd}")
        print("Usage: python3 scripts/sync_books.py [split|merge|validate]")
        sys.exit(1)


if __name__ == "__main__":
    main()
