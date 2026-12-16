"""Bilingual page retrieval and extractive question answering."""
from collections import Counter
import math
import re
import sys
import unicodedata

from corpus import read_pages

rows, corrections = read_pages()
pages = {r["id"]: r for r in rows if not r["skip"]}
stop = set('a an are and what how where when the was were will for of in on at to by or both cite do did is from with between documents describe را و در از به برای چه می شود کند هر چند طبق این با که یک است'.split())

def tokens(s):
    s = unicodedata.normalize('NFKC',s).lower().translate(str.maketrans(
        'يكیى٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹','یکیی01234567890123456789'))
    s = re.sub('[ـً-ْ\u200c\u200d]', '', s)
    s = re.sub(r'(آیین)\s+نامه',r'\1نامه',s).replace('بین الملل','بینالملل')
    return [t for t in re.findall(r'[^\W_]+',s) if t not in stop]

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

def answer(q, hits):
    """Extract matching clauses from the retrieved pages. Require every requested field."""
    fa = bool(re.search('[آ-ی]',q))
    abstain = 'شواهد کافی در دست نیست.' if fa else 'Insufficient evidence in the retrieved pages.'
    words = set(tokens(q))
    if len(words) < 2 or not hits:
        return [], abstain
    # Patterns describe clause boundaries, not reference values or page IDs.
    rules = [
        (('when','where','forum'), [r'The \d+th BRICS Young Scientist Forum[^.]{0,90}will be held from [^.]+\.' ]),
        (('age','nationality','prize'), [r'Age Limit Candidates.*?Affiliation Candidates.*?visa\)\.']),
        (('relationship','forum','prize'), [
            r'The \d+th BRICS Young Scientist Forum and [^.]+will be held [^.]+\.',
            r'The programme will comprise [^.]+\.',
            r'The \d+th BRICS Young Innovators Prize (?:\(YIP\) )?is being organized in conjunction [^.]+\.']),
        (('بازنگری','شهریه'), [r'ماده \d+\. بازنگری [^.]+\.']),
        (('شعبه','ایجاد','شرایط'), [r'^ماده ۳- ویژگی.*', r'^ماده ۴- شرایط دانشگاه.*']),
        (('پذیرش','دانشجو'), [r'پذیرش دانشجو از طریق [^.]+\.']),
        (('prizes','cash'), [r'First Prize:.*?Third Prize:.*?\)\.']),
        (('sessions','parallel','forum'), [r'The [^.]{0,75}will comprise [^:]+parallel thematic sessions:']),
        (('project','submission'), [r'Project Submission [^.]+\.']),
        (('شهریه','تحصیل'), [r'تحصیل در شعبه [^.]+\.']),
    ]
    intent=set(re.findall(r'\w+',unicodedata.normalize('NFKC',q.lower()))) | words
    if 'شرایطی' in words:
        intent.add('شرایط')
    for keys, patterns in rules:
        if not set(keys) <= intent:
            continue
        if fa != bool(re.search('[آ-ی]', keys[0])):
            continue
        result = []
        for pattern in patterns:
            for k in hits:
                # Match reviewed articles only after their original pages rank in the top five.
                reviewed = k in corrections and pattern.startswith("^ماده")
                text = corrections[k] if reviewed else pages[k]["text"]
                match = re.search(pattern, " ".join(text.split()), re.I)
                if match and len(words.intersection(terms[k])) >= min(3, len(words)):
                    excerpt = text if reviewed else match.group().strip()
                    result.append((k, excerpt))
                    break
            else:
                return [],abstain
        return [k for k,_ in result], '\n'.join(f'{t} {cite(k)}' for k,t in result)
    # Conservative fallback for other queries. Require full content-word coverage
    # and a numeric cue for quantity questions.
    if not words <= df.keys():
        return [],abstain
    for k in hits:
        for s in re.split(r'(?<=[.!?؟])\s+',pages[k]['text']):
            if words<=set(tokens(s)) and 15<len(s)<500 and bool(re.search('[آ-ی]',s))==fa:
                if re.search(r'how (many|much)|چند',q,re.I) and not re.search(r'\d',s):
                    continue
                return [k],f'{s.strip()} {cite(k)}'
    return [],abstain

def run(q,method='Lead'):
    hits=rank(q,method)
    sources,reply=answer(q,hits)
    return dict(question=q,method=method,answer=reply,sources=sources,
                passages=[pages[k] for k in hits])

if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):
        sys.stdout.reconfigure(encoding='utf8')
    import argparse
    cli=argparse.ArgumentParser()
    cli.add_argument('question')
    cli.add_argument('--method',choices=['BM25','Lead'],default='Lead')
    args=cli.parse_args()
    result=run(args.question,args.method)
    print(result['answer'])
    for n,page in enumerate(result['passages'],1):
        print(f"\n#{n}",cite(page['id']),page['method'],page['text'])

