"""Evaluate both settings on the same questions and evidence groups."""
from rag import pages, retrieve

# Each inner set contains interchangeable pages for one required fact.
CASES = [
    ("When and where was the 11th BRICS Young Scientist Forum scheduled?",
     [{'D01.1', 'D03.7', 'D03.1'}]),
    ("What are the age and nationality or residency requirements for the 9th BRICS Young Innovators Prize?",
     [{'D01.2', 'D03.3'}]),
    ("آیین‌نامه توزیع درآمد شهریه دانشجویان بین‌الملل هر چند وقت یکبار بازنگری می‌شود؟",
     [{'D12.3'}]),
    ("آیین‌نامه ایجاد شعب دانشگاه‌های ایران در خارج از کشور چه شرایطی را برای ایجاد شعبه ذکر می‌کند؟",
     [{'D07.1'}, {'D07.2'}]),
    ("How do the BRICS concept note and the prize terms describe the relationship between the Forum and the Prize? Cite both documents.",
     [{'D03.7', 'D03.3'}, {'D01.1'}]),
    ("What exact score did the jury award to the first-place project in the 9th BRICS Young Innovators Prize?",
     []),
    ("طبق آیین‌نامه ایجاد شعب دانشگاه‌های ایران در خارج از کشور، پذیرش دانشجو در شعبه چگونه انجام می‌شود؟",
     [{'D07.2'}]),
    ("What are the first, second and third cash prizes in the Young Innovators Prize terms?",
     [{'D01.4'}]),
    ("How many parallel thematic sessions will the 11th BRICS Young Scientist Forum comprise?",
     [{'D03.5'}]),
    ("Which hotel was selected for delegate accommodation at the 11th BRICS Young Scientist Forum?",
     []),
]


def evaluate(method):
    hits = complete = covered = answerable = absent = correct_refusals = 0
    both_documents = False
    for number, (question, groups) in enumerate(CASES, 1):
        passages, cited = retrieve(question, method)
        ids = list(passages)
        sources = set(cited)
        if len(set(ids)) != 5 or not sources.issubset(ids):
            raise ValueError(f"Invalid passages or citations for Q{number}")
        if groups:
            answerable += 1
            if any(not group.issubset(pages) for group in groups):
                raise ValueError(f"Missing reference page for Q{number}")
            hits += any(group.intersection(ids) for group in groups)
            complete += all(group.intersection(ids) for group in groups)
            covered += all(group.intersection(sources) for group in groups)
        else:
            absent += 1
            correct_refusals += cited == []
        if number == 5:
            both_documents = {"D01", "D03"} <= {k.split(".")[0] for k in ids}

    return {
        "Hit@5": f"{hits}/{answerable} ({hits / answerable:.1%})",
        "Complete evidence": f"{complete}/{answerable}",
        "Citations covering all groups": f"{covered}/{answerable}",
        "Correct abstentions": f"{correct_refusals}/{absent}",
        "Q5 both documents retrieved": "Yes" if both_documents else "No",
    }


if __name__ == "__main__":
    baseline = evaluate("BM25")
    lead = evaluate("Lead")
    print(f"{'Metric':<32}{'BM25':>14}{'Lead':>14}")
    print("-" * 60)
    for metric in baseline:
        print(f"{metric:<32}{baseline[metric]:>14}{lead[metric]:>14}")
