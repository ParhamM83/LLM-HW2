# HW2 · Bilingual PDF question answering

## Required packages

**Search and evaluation** require only Python 3.10 or later and the included [page collection](CORPUS.md). Both run offline with the standard library. No API key is needed.

**Rebuilding the corpus** with `extract.py` requires four additional packages. The installation command is in the rebuild section below.

| Package | Purpose |
|---|---|
| `pypdf` | Read embedded text from PDF pages |
| `pypdfium2` | Render scanned pages as images |
| `Pillow` | Pass the rendered images to the OCR engine |
| `tesserocr` | Recognize Persian text using the included language model |

## Run search and evaluation

Run these commands from the project directory in a UTF-8 terminal.

```sh
python rag.py "When and where was the 11th BRICS Young Scientist Forum scheduled?"
python rag.py --method BM25 "How many parallel thematic sessions will the 11th BRICS Young Scientist Forum comprise?"
python rag.py "طبق آیین‌نامه ایجاد شعب دانشگاه‌های ایران در خارج از کشور، پذیرش دانشجو در شعبه چگونه انجام می‌شود؟"
python evaluate.py
```

On Windows, use `py` if that is your Python launcher. Each query prints an answer with citations or an abstention, followed by five original pages. Lead is the default. BM25 disables the extra weight for matches near the start of a page.

Evaluation prints both runs for ten questions, including page IDs, cited answers, Q5 source presence, coverage and abstention counts. It leaves files unchanged. See [REPORT.md](REPORT.md) for the page ID key, reference answers and manual checks. Page overlap alone cannot verify a claim.

## Optional rebuild from the 13 original PDFs

Keep the original PDF filenames and the supplied Persian model in `data/`. These commands use Python 3.12 on Windows.

```sh
python -m pip install pypdf==6.21.4 pypdfium2==5.13.0 Pillow tesserocr==2.13.0
python extract.py
python evaluate.py
```

Extraction replaces the page section of CORPUS.md and preserves its two reviewed transcriptions. Keep a copy to reproduce the reported rankings exactly. The rebuild uses PDFium to render scans and Tesseract for Persian OCR. Rendering and OCR differences can change matches. The Python binding `tesserocr` reads each image in memory using [Persian Tesseract data](data/fas.traineddata) ([Apache 2.0 license](data/LICENSE-tessdata.txt)).

The Markdown headings and fenced text are read by corpus.py. Keep their formatting intact. Document IDs follow sorted filenames. The skip decisions, corrections, evidence groups and topic-specific answer rules are tied to this collection. Review the cited pages when trying new questions.
