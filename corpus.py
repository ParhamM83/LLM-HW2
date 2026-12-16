"""Round-trip page records and reviewed transcriptions as Markdown."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CORPUS = ROOT / "CORPUS.md"
DIVIDER = "\n\n## Extracted pages\n"
FENCE = "\n```text\n"
END = "\n```"


def write_pages(rows, notes):
    blocks = []
    for row in rows:
        if END in row["text"]:
            raise ValueError(f"Unexpected Markdown fence in {row['id']}")
        header = " | ".join([row["id"], row["file"], row["method"], row["skip"] or "indexed"])
        blocks.append("### " + header + FENCE + row["text"] + END)
    content = notes + DIVIDER + "\n" + "\n\n".join(blocks) + "\n"
    CORPUS.write_text(content, encoding="utf8", newline="\n")


def read_pages():
    notes, body = CORPUS.read_text(encoding="utf8").split(DIVIDER)
    corrections = {}
    for block in notes.split("\n### ")[1:]:
        key, text = block.split(FENCE)
        corrections[key] = text.rstrip().removesuffix(END)
    rows = []
    for block in body.split("\n### ")[1:]:
        header, text = block.split(FENCE)
        key, filename, method, status = header.split(" | ")
        rows.append(dict(id=key, file=filename, page=int(key.split(".")[1]),
                         method=method, text=text.rstrip().removesuffix(END),
                         skip="" if status == "indexed" else status))
    return rows, corrections
