"""Bilingual page retrieval and cited excerpt selection."""
import argparse
from collections import Counter
import math
import re
import sys
import unicodedata

from corpus import read_pages

rows, corrections = read_pages()
pages = {r["id"]: r for r in rows if not r["skip"]}
STOP = set((
    "a an are and what how where when the was were will for of in on at to by or "
    "both cite do did is from with between documents describe "
    "را و در از به برای چه می شود کند هر چند طبق این با که یک است"
).split())
FOLD = str.maketrans("يكیى٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "یکیی01234567890123456789")


def tokens(text):
    """Normalize only the search copy, preserving the original page for citation."""
    text = unicodedata.normalize("NFKC", text).lower().translate(FOLD)
    text = re.sub("[ـً-ْ\u200c\u200d]", "", text)
    text = re.sub(r"آیین\s+نامه", "آییننامه", text).replace("بین الملل", "بینالملل")
    return [word for word in re.findall(r"[^\W_]+", text) if word not in STOP]


terms = {key: tokens(page["text"]) for key, page in pages.items()}
counts = {key: Counter(words) for key, words in terms.items()}
headings = {key: set(words[:40]) for key, words in terms.items()}
lengths = {key: len(words) for key, words in terms.items()}
df = Counter(term for doc in counts.values() for term in doc)
avg = sum(lengths.values()) / len(lengths)
idf = {term: math.log((len(pages) + 1) / (freq + 0.5)) for term, freq in df.items()}


def rank(q, method="BM25"):
    if method not in ("BM25", "Lead"):
        raise ValueError(f"Unknown retrieval method {method}")
    query = Counter(tokens(q))

    def score(key):
        doc = counts[key]
        penalty = 1.5 * (0.25 + 0.75 * lengths[key] / avg)
        common = sorted(query.keys() & doc.keys())
        base = sum(query[t] * idf[t] * 2.5 * doc[t] / (doc[t] + penalty) for t in common)
        if method == "Lead":
            base += sum(idf[t] for t in common if t in headings[key])
        return base

    return sorted(pages, key=lambda key: (-score(key), key))[:5]


def cite(k):
    return f"[{pages[k]['file']}, p. {pages[k]['page']}]"


def excerpts(key):
    """Keep one or two consecutive sentences within a paragraph."""
    for block in re.split(r"\n\s*\n|\n(?=ماده\s)", pages[key]["text"]):
        sentences = re.split(r"(?<=[.!?؟])\s+", " ".join(block.split()))
        for i in range(len(sentences)):
            for end in range(i + 1, min(i + 2, len(sentences)) + 1):
                text = " ".join(sentences[i:end])
                if 15 <= len(text) <= 450:
                    yield text


def query_terms(question, persian, multiple):
    """Separate the requested detail from the surrounding topic."""
    fillers = "which who why many much whose چگونه چرا آیا میشود میکند"
    query = set(tokens(question)) - set(fillers.split())
    if persian:
        def stem(t):
            return t[:-1] if t.endswith("ی") and df[t[:-1]] > 2 * df[t] else t

        query = {stem(t) for t in query}
        focus = re.split(r"[,،]|\b(?:چه|چند)\b", question)[-1]
        detail = {stem(t) for t in tokens(focus)} & query
    elif multiple:
        detail = set(tokens(re.split(r"\bbetween\b", question, flags=re.I)[-1])) & query
    else:
        # Capitalized names often identify the topic rather than the detail.
        detail = set(re.findall(r"\b[a-z]+\b", question)) & query
    return query, detail if detail.intersection(df) else query


def candidates(question, hits, query, detail, persian):
    # Words repeated throughout the top five distinguish excerpts less well.
    weights = {}
    for term in sorted(query):
        frequency = sum(term in counts[k] for k in hits)
        weight = idf.get(term, 1.5) / math.sqrt(1 + frequency)
        weights[term] = weight if term in detail else weight / 4
    total = sum(weights.values())
    minimum = 0.75 if re.search(r"\bexact\b", question, re.I) else 0.30

    needs_date = re.search(r"\bwhen\b", question, re.I)
    for key in hits:
        context = sum(idf[t] for t in weights if t in counts[key])
        for text in excerpts(key):
            if bool(re.search("[آ-ی]", text)) != persian:
                continue
            if needs_date and not re.search(r"\b(?:\d+|\w+day)\b", text, re.I):
                continue
            words = tokens(text)
            shared = set(words) & query
            focus = shared & detail
            if len(detail) == 2 and len(focus) < 2:
                continue
            if len(shared) < min(2, len(query)) or not focus:
                continue
            coverage = sum(weights[t] for t in sorted(shared)) / total
            if coverage < minimum:
                continue
            # Prefer concise evidence with broad coverage on a relevant page.
            score = context ** 2 * coverage ** 2 * len(focus) / math.sqrt(10 + len(words))
            last_match = max(i for i, word in enumerate(words, 1) if word in shared)
            if text[-1] not in ".!?؟":
                score *= 0.6
            # A match near the beginning is more likely to be the subject.
            score *= 1 + len(shared) / last_match
            yield score, key, text


def expand(key, text, hits, query):
    """Use a reviewed section when the excerpt matches its content."""
    words = set(tokens(text))
    reviewed = corrections.get(key, "")
    if reviewed and len(words.intersection(tokens(reviewed))) >= 0.8 * len(words):
        for other in sorted(hits, key=lambda k: pages[k]["page"]):
            if other not in corrections or pages[other]["file"] != pages[key]["file"]:
                continue
            section = corrections[other].strip()
            adjacent = abs(pages[other]["page"] - pages[key]["page"]) == 1
            if other == key or (adjacent and len(query.intersection(tokens(section))) >= 2):
                yield other, section
    else:
        if pages[key]["method"] == "OCR":
            text = re.sub(r"^\d+-\d+-\s+", "", text)
        yield key, text


def short_match(key, query):
    """Show relevant context even when no excerpt meets the answer threshold."""
    def score(text):
        shared = query.intersection(tokens(text))
        return sum(idf[t] for t in sorted(shared) if t in idf), -len(text)

    words = pages[key]["text"].split()
    windows = (" ".join(words[i:i + 40]) for i in range(0, len(words), 20))
    window = max(windows, key=score)
    sentence = max(excerpts(key), key=score, default="")
    if score(sentence)[0] >= score(window)[0] > 0:
        return sentence
    return window


def retrieve(question, method="Lead"):
    """Select one passage per ranked page and mark those used in the answer."""
    hits = rank(question, method)
    persian = bool(re.search("[آ-ی]", question))
    multiple = bool(re.search(r"\bboth (documents|sources|files)\b|هر دو (سند|منبع)", question, re.I))
    query, detail = query_terms(question, persian, multiple)
    best = {}
    if query and len(query - df.keys()) <= max(1, len(query) // 4):
        for score, key, text in candidates(question, hits, query, detail, persian):
            if key not in best or score > best[key][0]:
                best[key] = (score, text)

    passages = {k: best[k][1] if k in best else short_match(k, query) for k in hits}
    selected = {}
    for key in sorted(best, key=lambda k: -best[k][0]):
        selected.setdefault(pages[key]["file"], key)
        if len(selected) == (2 if multiple else 1):
            break
    else:
        return passages, []

    cited = []
    for key in selected.values():
        for source, text in expand(key, passages[key], hits, query):
            passages[source] = text
            cited.append(source)
    return passages, cited


def answer(question, passages, cited):
    if not cited:
        return ("شواهد کافی در دست نیست." if re.search("[آ-ی]", question)
                else "Insufficient evidence in the retrieved passages.")
    return "\n".join(f"{passages[k]} {cite(k)}" for k in cited)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    cli = argparse.ArgumentParser()
    cli.add_argument("question")
    cli.add_argument("--method", choices=["BM25", "Lead"], default="Lead")
    args = cli.parse_args()
    passages, cited = retrieve(args.question, args.method)
    print("Answer")
    print(answer(args.question, passages, cited))
    print("\nTop 5 passages")
    for n, (key, text) in enumerate(passages.items(), 1):
        print(f"\n{n}. {cite(key)}")
        print(text)
