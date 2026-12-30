"""Split a PDF into page-aware chunks and find the ones that match a question."""
from dataclasses import dataclass

from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel


@dataclass(frozen=True)
class Chunk:
    page: int
    text: str


def read_pages(pdf) -> list[str]:
    """Return the text of each page. Image-only pages come back empty."""
    return [(page.extract_text() or "").strip() for page in PdfReader(pdf).pages]


def chunk_pages(pages: list[str], size: int = 120, overlap: int = 30) -> list[Chunk]:
    """Cut every page into overlapping word windows, keeping the page number."""
    if not 0 <= overlap < size:
        raise ValueError("overlap must be at least 0 and smaller than size")
    chunks = []
    for number, text in enumerate(pages, start=1):
        words = text.split()
        for start in range(0, len(words), size - overlap):
            chunks.append(Chunk(number, " ".join(words[start : start + size])))
            if start + size >= len(words):
                break
    return chunks


class Retriever:
    """TF-IDF search. It runs locally, so finding a page needs no API key."""

    def __init__(self, chunks: list[Chunk]):
        if not chunks:
            raise ValueError("No readable text found. Is this a scanned PDF?")
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(
            stop_words="english", ngram_range=(1, 2), sublinear_tf=True
        )
        self.matrix = self.vectorizer.fit_transform(c.text for c in chunks)

    def search(self, question: str, k: int = 4) -> list[tuple[Chunk, float]]:
        scores = linear_kernel(self.vectorizer.transform([question]), self.matrix)[0]
        best = scores.argsort()[::-1][:k]
        return [(self.chunks[i], float(scores[i])) for i in best if scores[i] > 0]
