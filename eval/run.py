"""Measure how often the right page is found: python eval/run.py"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from retrieval import Retriever, chunk_pages, read_pages  # noqa: E402


def main() -> None:
    notes = HERE / "ml-notes.pdf"
    if not notes.exists():
        from make_notes import build

        build(notes)
    retriever = Retriever(chunk_pages(read_pages(notes)))
    rows = list(csv.DictReader(open(HERE / "questions.csv", encoding="utf-8")))
    first = top3 = 0
    for row in rows:
        pages = [chunk.page for chunk, _ in retriever.search(row["question"], k=3)]
        want = int(row["page"])
        first += pages[:1] == [want]
        top3 += want in pages
        if pages[:1] != [want]:
            print(f"missed first place: {row['question']} (wanted {want}, got {pages})")
    print(f"Right page first: {first}/{len(rows)}\nRight page in top 3: {top3}/{len(rows)}")


if __name__ == "__main__":
    main()
