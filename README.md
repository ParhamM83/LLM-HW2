# HW2 · Bilingual PDF question answering

## Setup

Use Python 3.10 or later. Search and evaluation run offline with the standard library and the included [page collection](CORPUS.md). No installation step is needed if Python is already available.

## Ask a question

Run these commands from the project directory in a UTF-8 terminal. On Windows, use `py` if that is your Python launcher.

```sh
python rag.py "When and where was the 11th BRICS Young Scientist Forum scheduled?"
python rag.py --method BM25 "آیین‌نامه توزیع درآمد شهریه دانشجویان بین‌الملل هر چند وقت یکبار بازنگری می‌شود؟"
python evaluate.py
```

[rag.py](rag.py) prints a cited answer or an abstention, followed by five short passages with filenames and physical page numbers. Pass any question in quotes. The default Lead setting rewards matches in the first 40 filtered words of a page. Use `--method BM25` for the baseline.

## How it works

1. [corpus.py](corpus.py) reads page text, physical page numbers, filenames and reviewed OCR sections.
2. [rag.py](rag.py) normalizes Persian and English text and ranks pages using BM25. Rare terms carry more weight. Repeated matches have diminishing returns, and page length affects the score.
3. The reader selects one passage per ranked page. It scores one or two consecutive sentences within a paragraph. If no excerpt qualifies as an answer, it still shows a nearby sentence or a window of up to 40 words for context. It favors coverage of the requested detail, early matches and concise excerpts. It can include related reviewed sections from adjacent retrieved pages. Asking for “both documents” requires two distinct files.
4. [evaluate.py](evaluate.py) compares both settings on ten questions. Reference pages are used only for evaluation. See [REPORT.md](REPORT.md) for rankings and manual checks.

Word overlap can miss paraphrases or return a related sentence that leaves the question unanswered. Inspect the printed pages when checking a new answer.

## Optional rebuild from the 13 original PDFs

Keep the original PDF filenames and the supplied Persian model in `data/`. These commands use Python 3.12 on Windows.

```sh
python -m pip install pypdf==6.21.4 pypdfium2==5.13.0 Pillow tesserocr==2.13.0
python extract.py
python evaluate.py
```

Extraction replaces the page section of CORPUS.md and preserves its two reviewed transcriptions. Keep a copy to reproduce the reported rankings exactly. The rebuild uses PDFium to render scans and Tesseract for Persian OCR. Rendering and OCR differences can change matches. The Python binding `tesserocr` reads each image in memory using [Persian Tesseract data](data/fas.traineddata) ([Apache 2.0 license](data/LICENSE-tessdata.txt)).

The Markdown headings and fenced text are read by corpus.py. Keep their formatting intact. Document IDs follow sorted filenames. The skip decisions, corrections and evaluation references belong to this collection.
