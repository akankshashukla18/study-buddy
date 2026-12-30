# 📚 Study Buddy

Ask your PDF notes a question and see which page the answer came from.

Most document chatbots send the whole file to the model. Study Buddy finds the four best-matching passages first, sends only those, and then checks the page numbers in the answer. If the model cites a page it was never shown, the app warns you.

## Results

The test asks 20 questions about an eight-page set of machine learning notes and checks how often the search finds the right page.

| Measure | Score |
| --- | --- |
| Right page ranked first | 17 of 20 |
| Right page in the top three | 19 of 20 |

This is a small test on short notes, so expect lower scores on long textbooks. The missed questions mostly use different words from the notes, which is a known limit of keyword search. Run it yourself with `pip install -r requirements-dev.txt`, then `python eval/run.py`.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Add a [Gemini API key](https://aistudio.google.com) in the sidebar to get written answers. Without one, the app still shows the matching pages.

## How it works

1. `retrieval.py` splits each page into overlapping chunks and ranks them with TF-IDF.
2. `answer.py` asks Gemini to answer only from those chunks, with page citations.
3. `app.py` is the Streamlit app.

Tests: `pip install -r requirements-dev.txt`, then `pytest`.

## Next

- Add embeddings, so questions in different words find the right page
- Read scanned PDFs

## Credits

Based on the Study Buddy starter from [Aaryan Shukla's Gemini workshop](https://github.com/contactaryanshukla14-lgtm/gemini-workshop). This version adds page-aware search, citation checks, the evaluation and tests. Written with AI assistance (Claude).
