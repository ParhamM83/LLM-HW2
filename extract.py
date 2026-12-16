"""Rebuild the page collection from the original bilingual PDFs."""
import pypdf
import pypdfium2 as pdfium
from tesserocr import PyTessBaseAPI

from corpus import ROOT, CORPUS, DIVIDER, write_pages


def extract(files):
    rows = []
    with PyTessBaseAPI(path=str(ROOT / "data"), lang="fas") as ocr:
        for index, file in enumerate(files):
            rows.extend(extract_pdf(index, file, ocr))
    return rows


def extract_pdf(index, file, ocr):
    with pdfium.PdfDocument(file) as document:
        for number, page in enumerate(pypdf.PdfReader(file).pages, 1):
            key = f"D{index:02}.{number}"
            text = page.extract_text()
            scan = len(text.strip()) < 30
            if scan:
                physical = document[number - 1]
                bitmap = physical.render(scale=1550 / physical.get_width(), grayscale=True)
                ocr.SetImage(bitmap.to_pil())
                text = ocr.GetUTF8Text()
                ocr.Clear()

            skip = "" if sum(c.isalpha() for c in text) >= 20 else "too little readable text"
            if file.name == "آیین نامه 1405.pdf" and number % 2 == 0:
                skip = "footer only" if number <= 8 else "blank scan with edge marks"
            yield dict(id=key, file=file.name, page=number, text=text,
                       method="OCR" if scan else "native", skip=skip)


if __name__ == "__main__":
    files = sorted((ROOT / "data").glob("*.pdf"))
    if len(files) != 13:
        raise SystemExit("Expected the 13 original PDFs in data/.")
    notes = CORPUS.read_text(encoding="utf8").split(DIVIDER)[0] if CORPUS.exists() else "# Corpus"
    rows = extract(files)
    write_pages(rows, notes)
    print(f"Indexed {sum(not r['skip'] for r in rows)} of {len(rows)} pages.")
