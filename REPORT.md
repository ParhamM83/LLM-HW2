# Bilingual PDF QA · HW2

**Both settings found relevant evidence for 8/8 answerable questions.** Only Lead retrieved the explicit joint-event statement in the Prize terms for Q5. I selected Lead for the final answers.

## Corpus and method

All 13 PDFs contributed pages. Of 93 physical pages, 17 had usable embedded text and 76 went through Persian Tesseract OCR. I indexed 53 OCR pages and all 17 native pages. The 23 excluded pages in D05 are even-numbered backs. Pages 2, 4, 6 and 8 contain footer material only. Even pages 10–46 are blank apart from scan marks. The [page collection](CORPUS.md) records each original passage, its extraction method and any exclusion reason. Pages with fewer than 30 characters after trimming leading and trailing whitespace went to OCR. The index also excludes passages with fewer than 20 letters after extraction.

Each passage is one physical page so tables and numbered clauses stay together. Search uses Unicode normalization, Arabic/Persian letter folding, ASCII digit conversion, removal of diacritics and zero-width joiners, and stopword filtering. The reader matches topic-specific clauses on the five retrieved pages and abstains if a required clause is missing. For other queries it looks for a sentence containing all filtered query words. I checked the cited clauses against the rendered PDFs and transcribed articles 3 and 4 where OCR mixed margin text into the body.

**BM25** uses k1 = 1.5 and b = 0.75. **Lead** adds the sum of IDF weights for distinct query terms in the first 40 filtered tokens. Everything else stays fixed. Each ID below combines a document code with a one-based physical page, so D03.7 means page 7 of the concept note.

| ID | PDF | Indexed / total | Method |
|---|---|---:|---|
| D00 | 1_30177000482.pdf | 5 / 5 | OCR |
| D01 | 9th BRICS YIP_Terms and Conditions.pdf | 6 / 6 | native |
| D02 | Appendix 2.pdf | 1 / 1 | OCR |
| D03 | Concept Note-11th BYSF and 9th BYIP.pdf | 8 / 8 | native |
| D04 | File Number 2-6.pdf | 8 / 8 | OCR |
| D05 | آیین نامه 1405.pdf | 23 / 46 | OCR |
| D06 | آیین نامه برنامه ریزی دوره مشترک.pdf | 4 / 4 | OCR |
| D07 | آیین نامه تاسیس شعب در خارج.pdf | 3 / 3 | OCR |
| D08 | آیین نامه تاسیس پردیس.pdf | 2 / 2 | OCR |
| D09 | آیین-نامه دوره_های مشترک.pdf | 5 / 5 | OCR |
| D10 | بخشنامه رشته_ها در پردیس.pdf | 1 / 1 | OCR |
| D11 | بخشنامه لزوم اخذ مجوز.pdf | 1 / 1 | OCR |
| D12 | نسخه 9 دستورالعمل.pdf | 3 / 3 | native |

## Ranked pages, best first

| Q | BM25 | Lead |
|---|---|---|
| 1 | D03.1 · D03.7 · D03.8 · D01.4 · D03.2 | D03.1 · D03.7 · D03.3 · D03.5 · D01.1 |
| 2 | D03.3 · D01.2 · D03.2 · D01.1 · D03.8 | D03.3 · D01.1 · D03.7 · D03.1 · D03.2 |
| 3 | D12.1 · D12.3 · D12.2 · D09.3 · D02.1 | D12.1 · D12.2 · D12.3 · D02.1 · D09.3 |
| 4 | D07.1 · D07.2 · D09.4 · D09.1 · D11.1 | D07.1 · D07.2 · D09.4 · D09.1 · D05.13 |
| 5 | D03.7 · D03.1 · D03.8 · D03.4 · D01.4 | D03.1 · D03.7 · D01.1 · D03.8 · D03.4 |
| 6 | D01.4 · D03.4 · D03.3 · D01.3 · D03.7 | D03.4 · D03.3 · D01.4 · D01.1 · D03.7 |
| 7 | D07.1 · D07.2 · D09.4 · D09.3 · D05.13 | D07.1 · D07.2 · D09.4 · D05.13 · D05.9 |
| 8 | D01.4 · D01.5 · D01.6 · D03.8 · D01.1 | D01.4 · D01.1 · D01.6 · D03.7 · D01.5 |
| 9 | D03.7 · D03.5 · D03.1 · D01.1 · D03.8 | D03.5 · D03.7 · D03.1 · D01.1 · D03.3 |
| 10 | D03.7 · D03.1 · D03.8 · D01.4 · D03.2 | D03.7 · D03.1 · D03.3 · D03.4 · D03.5 |

Hit@5 counts an answerable question when any supporting page appears. Complete coverage requires every evidence group, including both pages for Q4 and both explicit sources for Q5. Q6 and Q10 are excluded from both denominators. The answer review checks factual accuracy against the references below and verifies that the cited text supports each claim. Abstentions are scored separately.

| Check | BM25 | Lead |
|---|---:|---:|
| Hit@5 | 8/8 (100%) | 8/8 (100%) |
| Complete coverage | 7/8 (87.5%) | 8/8 (100%) |
| Q5 both filenames present | Yes | Yes |
| Correct answers among answerable questions | 7/8 | 8/8 |
| Fully supported responses among answers given | 7/7 | 8/8 |
| Correct abstentions on absent answers | 2/2 | 2/2 |
| Unnecessary abstentions | Q5 | None |

## Verified reference evidence and final answers

The concise answers below summarize the Lead extracts. Run `python evaluate.py` for the exact extracts and citations from both settings. Q7–Q10 are additional questions. Q7 requires Persian OCR and Q10 tests missing evidence.

### Q1 · When and where was the 11th BRICS Young Scientist Forum scheduled?

The Forum was scheduled for **2–6 November 2026 in Bengaluru, India**. [Concept Note-11th BYSF and 9th BYIP.pdf, p. 1] The logistics section confirms both details. [Concept Note-11th BYSF and 9th BYIP.pdf, p. 7]

### Q2 · What are the age and nationality or residency requirements for the 9th BRICS Young Innovators Prize?

Candidates had to be **under 40 by 31 December 2026** and affiliated with a BRICS country through nationality by birth or naturalization, or through a permanent residency visa. [Concept Note-11th BYSF and 9th BYIP.pdf, p. 3]

**Reference check.** The same requirements appear in the Prize terms, which BM25 retrieved at rank 2 and Lead missed in its top five. [9th BRICS YIP_Terms and Conditions.pdf, p. 2]

### Q3 · آیین‌نامه توزیع درآمد شهریه دانشجویان بین‌الملل هر چند وقت یکبار بازنگری می‌شود؟

طبق ماده ۹، آیین‌نامه **هر سال** بازنگری می‌شود. [نسخه 9 دستورالعمل.pdf, p. 3]

### Q4 · آیین‌نامه ایجاد شعب دانشگاه‌های ایران در خارج از کشور چه شرایطی را برای ایجاد شعبه ذکر می‌کند؟

طبق ماده ۳، مجوز هیأت امنای دانشگاه و شورای گسترش آموزش عالی بر اساس طرح توجیهی، انتخاب کشور با اولویت کشورهای مسلمان و منطقه‌ای مورد تأیید وزارت، و موافقت وزارت علوم یا آموزش عالی کشور میزبان لازم است. [آیین نامه تاسیس شعب در خارج.pdf, p. 1]

طبق ماده ۴، دانشگاه باید در رتبه‌بندی ISC جزو دانشگاه‌های برتر باشد، مگر اینکه مأموریت برون‌مرزی داشته باشد. داشتن هیأت ممیزه، زیرساخت سخت‌افزاری و نرم‌افزاری مطابق معیارهای شورا، حداقل شاخص‌های هیأت علمی هر رشته و برنامه آموزشی مصوب شورای برنامه‌ریزی نیز لازم است. با رعایت ضوابط، همکاری با دانشگاه خارجی برای تأسیس شعبه در کشور ثالث مجاز است. [آیین نامه تاسیس شعب در خارج.pdf, p. 2]

### Q5 · How do the BRICS concept note and the prize terms describe the relationship between the Forum and the Prize? Cite both documents.

The concept note includes the Prize in the Forum programme. [Concept Note-11th BYSF and 9th BYIP.pdf, p. 7] The terms say the Prize is organized in conjunction with the Forum, sharing its dates and venue. [9th BRICS YIP_Terms and Conditions.pdf, p. 1]

### Q6 · What exact score did the jury award to the first-place project in the 9th BRICS Young Innovators Prize?

**Insufficient evidence.** The rubric gives a maximum of 60 points, without reporting the winning score. [9th BRICS YIP_Terms and Conditions.pdf, p. 4] The concept note describes ranking and awards. [Concept Note-11th BYSF and 9th BYIP.pdf, p. 4]

### Q7 · طبق آیین‌نامه ایجاد شعب دانشگاه‌های ایران در خارج از کشور، پذیرش دانشجو در شعبه چگونه انجام می‌شود؟

طبق بند ۵-۲، پذیرش از طریق آزمون اختصاصی یا مصاحبه و بررسی سوابق علمی، آموزشی و عمومی در کشور محل استقرار شعبه انجام می‌شود. [آیین نامه تاسیس شعب در خارج.pdf, p. 2]

### Q8 · What are the first, second and third cash prizes in the Young Innovators Prize terms?

First place receives **USD 25,000**, second **USD 15,000**, and third **USD 10,000**. [9th BRICS YIP_Terms and Conditions.pdf, p. 4]

### Q9 · How many parallel thematic sessions will the 11th BRICS Young Scientist Forum comprise?

The Forum was to comprise **three** parallel thematic sessions. [Concept Note-11th BYSF and 9th BYIP.pdf, p. 5]

### Q10 · Which hotel was selected for delegate accommodation at the 11th BRICS Young Scientist Forum?

**Insufficient evidence.** The concept note says accommodation details will be shared separately in an Administrative/Logistics Circular. No hotel is named in the archive. [Concept Note-11th BYSF and 9th BYIP.pdf, p. 7]

## Error analysis

1. **Document presence overstates Q5 coverage.** Baseline rank 5 was D01.4, which links final evaluation to the Forum but does not explicitly describe joint organization. The reader abstained. Lead raised D01.1 to rank 3 because its opening names the terms and both events.
2. **The opening can hide a better match.** On Q2 the terms eligibility table (D01.2) dropped from rank 2 to outside the top five because it starts midway through the page. The duplicate Prize table on D03.3 rescued the answer. Without it, an opening-weighted search could return the Forum eligibility table instead.

These are small, in-domain development results. The rules were written with the questions in view. These scores apply to the supplied Markdown snapshot.
