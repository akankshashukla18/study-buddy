import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1]))
from answer import NOT_FOUND, ask, build_prompt, cited_pages, unsupported_pages
from retrieval import Chunk, Retriever, chunk_pages


def test_chunks_overlap_and_keep_page_numbers():
    chunks = chunk_pages(["a b c d e f", "", "x y"], size=4, overlap=2)
    assert chunks == [Chunk(1, "a b c d"), Chunk(1, "c d e f"), Chunk(3, "x y")]


def test_overlap_must_be_smaller_than_size():
    with pytest.raises(ValueError):
        chunk_pages(["a b"], size=2, overlap=2)


def test_search_finds_the_right_page():
    retriever = Retriever([Chunk(1, "entropy and information gain"), Chunk(2, "centres of clusters")])
    assert retriever.search("information gain")[0][0].page == 1
    assert retriever.search("photosynthesis") == []


def test_empty_document_is_refused():
    with pytest.raises(ValueError):
        Retriever([])


def test_citations_are_checked():
    chunks = [Chunk(3, "recall")]
    assert "[p. 3]" in build_prompt("?", chunks)
    assert cited_pages("Yes [p. 3] and [p. 9]") == {3, 9}
    assert unsupported_pages("Yes [p. 3] and [p. 9]", chunks) == {9}


def test_no_chunks_means_no_api_call():
    assert ask("no-key", "anything", []) == NOT_FOUND
