# Bilingual PDF QA · HW2

**Both settings found relevant evidence for 8/8 answerable questions.** Only Lead retrieved the explicit joint-event statement in the Prize terms for Q5. Lead produced more answers with supporting citations.

## Corpus and method

All 13 PDFs contributed pages. Of 93 physical pages, 17 had usable embedded text and 76 went through Persian Tesseract OCR. I indexed 53 OCR pages and all 17 native pages. The 23 excluded pages in D05 are even-numbered backs. Pages 2, 4, 6 and 8 contain footer material only. Even pages 10–46 are blank apart from scan marks. The [page collection](CORPUS.md) records each original passage, its extraction method and any exclusion reason. Pages with fewer than 30 characters after trimming leading and trailing whitespace went to OCR. The index also excludes passages with fewer than 20 letters after extraction.

Retrieval has two stages. First, rank physical pages. Then select one short passage from each of the top five, keeping their order. Search uses Unicode normalization, Arabic/Persian letter folding, ASCII digit conversion, removal of diacritics and zero-width joiners, and stopword filtering. The reader considers one or two consecutive sentences of up to 450 characters in total within a paragraph. When none qualifies, a sentence or a window of up to 40 words provides context only. Reviewed OCR sections can be longer. It favors short excerpts that cover the question’s key terms early and come from a relevant page. It downweights terms repeated across the retrieved pages. The minimum weighted overlap is 30%, rising to 75% for requests using “exact”. Questions explicitly requesting both documents require excerpts from two files.

For noisy OCR, an excerpt with at least 80% of its distinct words in a reviewed section can expand to that section and a related reviewed section on an adjacent retrieved page. The two reviewed transcriptions cover articles 3 and 4 of D07. Page ranking always uses the original extraction.

**BM25** uses k1 = 1.5 and b = 0.75. **Lead** adds the sum of IDF weights for distinct query terms in the first 40 filtered tokens. Everything else stays fixed. Each ID below combines a document code with a one-based physical page, so D03.7 means page 7 of the concept note.

| ID  | PDF                                     | Indexed / total | Method |
| --- | --------------------------------------- | --------------: | ------ |
| D00 | 1_30177000482.pdf                       |           5 / 5 | OCR    |
| D01 | 9th BRICS YIP_Terms and Conditions.pdf  |           6 / 6 | native |
| D02 | Appendix 2.pdf                          |           1 / 1 | OCR    |
| D03 | Concept Note-11th BYSF and 9th BYIP.pdf |           8 / 8 | native |
| D04 | File Number 2-6.pdf                     |           8 / 8 | OCR    |
| D05 | آیین نامه 1405.pdf                      |         23 / 46 | OCR    |
| D06 | آیین نامه برنامه ریزی دوره مشترک.pdf    |           4 / 4 | OCR    |
| D07 | آیین نامه تاسیس شعب در خارج.pdf         |           3 / 3 | OCR    |
| D08 | آیین نامه تاسیس پردیس.pdf               |           2 / 2 | OCR    |
| D09 | آیین-نامه دوره_های مشترک.pdf            |           5 / 5 | OCR    |
| D10 | بخشنامه رشته_ها در پردیس.pdf            |           1 / 1 | OCR    |
| D11 | بخشنامه لزوم اخذ مجوز.pdf               |           1 / 1 | OCR    |
| D12 | نسخه 9 دستورالعمل.pdf                   |           3 / 3 | native |

## Passage sources, best first

| Q   | BM25                                   | Lead                                   |
| --- | -------------------------------------- | -------------------------------------- |
| 1   | D03.1 · D03.7 · D03.8 · D01.4 · D03.2  | D03.1 · D03.7 · D03.3 · D03.5 · D01.1  |
| 2   | D03.3 · D01.2 · D03.2 · D01.1 · D03.8  | D03.3 · D01.1 · D03.7 · D03.1 · D03.2  |
| 3   | D12.1 · D12.3 · D12.2 · D09.3 · D02.1  | D12.1 · D12.2 · D12.3 · D02.1 · D09.3  |
| 4   | D07.1 · D07.2 · D09.4 · D09.1 · D11.1  | D07.1 · D07.2 · D09.4 · D09.1 · D05.13 |
| 5   | D03.7 · D03.1 · D03.8 · D03.4 · D01.4  | D03.1 · D03.7 · D01.1 · D03.8 · D03.4  |
| 6   | D01.4 · D03.4 · D03.3 · D01.3 · D03.7  | D03.4 · D03.3 · D01.4 · D01.1 · D03.7  |
| 7   | D07.1 · D07.2 · D09.4 · D09.3 · D05.13 | D07.1 · D07.2 · D09.4 · D05.13 · D05.9 |
| 8   | D01.4 · D01.5 · D01.6 · D03.8 · D01.1  | D01.4 · D01.1 · D01.6 · D03.7 · D01.5  |
| 9   | D03.7 · D03.5 · D03.1 · D01.1 · D03.8  | D03.5 · D03.7 · D03.1 · D01.1 · D03.3  |
| 10  | D03.7 · D03.1 · D03.8 · D01.4 · D03.2  | D03.7 · D03.1 · D03.3 · D03.4 · D03.5  |

Hit@5 uses reference page IDs. A hit means at least one supporting page appears among the five passage sources. The manual review checks the actual excerpts. Complete coverage requires every evidence group, including both pages for Q4 and both explicit sources for Q5. Q6 and Q10 are excluded from both denominators. The answer review checks factual accuracy against the references below and verifies that the cited text supports each claim. Abstentions are scored separately.

| Check                                  |        BM25 |       Lead |
| -------------------------------------- | ----------: | ---------: |
| Hit@5                                  |  8/8 (100%) | 8/8 (100%) |
| Complete coverage                      | 7/8 (87.5%) | 8/8 (100%) |
| Q5 both filenames present              |         Yes |        Yes |
| Cited all predefined evidence groups   |         7/8 |        8/8 |
| Correct and supported answers (manual) |         7/8 |        8/8 |
| Correct abstentions                    |         2/2 |        2/2 |

## Answer review and error analysis

| Question | BM25 citations | Lead citations | Manual review                                    |
| -------- | -------------- | -------------- | ------------------------------------------------ |
| Q1       | D03.7          | D03.7          | Both give dates and venue                        |
| Q2       | D01.2          | D03.3          | Both give the age limit and affiliation criteria |
| Q3       | D12.3          | D12.3          | Both state annual review                         |
| Q4       | D07.1, D07.2   | D07.1, D07.2   | Both return the two reviewed articles            |
| Q5       | D03.7, D01.4   | D03.7, D01.1   | Only Lead explicitly confirms joint organization |
| Q6       | Abstained      | Abstained      | No winning score reported                        |
| Q7       | D07.2          | D07.2          | Both give the admissions procedure               |
| Q8       | D01.4          | D01.4          | All three amounts correct                        |
| Q9       | D03.5          | D03.5          | Both give three sessions                         |
| Q10      | Abstained      | Abstained      | No hotel identified                              |

**Q5 shows why file presence can mislead.** BM25 retrieved both documents, but its excerpt from the terms mentions a shared closing ceremony. That leaves the relationship only partly explained. Lead retrieved D01.1 at rank 3 and quoted the explicit statement that the Prize is organized in conjunction with the Forum.

**Q2 shows a risk of weighting the opening.** The eligibility table on D01.2 starts well into the page. It fell from rank 2 with BM25 to outside Lead’s top five. Lead still answered correctly because D03.3 repeats the requirements.

These are development results on the supplied questions. The scoring heuristics were adjusted using this set. An additional question asking who organizes the Prize returned a related excerpt that did not identify the organizer. Lexical matching can fail even when the answer is present.

## Reference answers and citations

The following answers were checked manually against the PDFs. They serve as the reference for judging the generated responses. Q7–Q10 are additional questions. Q7 requires Persian OCR and Q10 tests missing evidence.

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

The concept note schedules both events together in Bengaluru on 2–6 November 2026. [Concept Note-11th BYSF and 9th BYIP.pdf, p. 7] The terms say the Prize is organized in conjunction with the Forum, sharing its dates and venue. [9th BRICS YIP_Terms and Conditions.pdf, p. 1]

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
