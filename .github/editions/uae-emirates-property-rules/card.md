<!--hf-->
<p align="center"><a href="https://github.com/taza-ae/uae-emirates-property-rules"><img src="img/cover.png" alt="Seven emirates, seven rulebooks: property rules of each emirate of the UAE with their official sources. By Taza." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# Property rules of the seven emirates

Who may own a home, the fees to register a sale and a mortgage, **how far rent may rise at renewal**, notice periods,
tenancy registration, the property register and where rent disputes go, for **each of the seven emirates of the UAE**
side by side. Every record has its value, conditions, the date it applies from, the law or official page with the
article, and the date the source was read. Federal rules (mortgage caps, Golden Visa) and replaced rules are separate
records. Cells without a readable official source are marked as gaps, not filled in.

Registering a home sale costs 2% of the price in Abu Dhabi and Umm Al Quwain, 4% in Dubai and Ras Al Khaimah and up to
5% for a foreign buyer in Sharjah; the rent rise allowed at renewal runs from 0% in Abu Dhabi (frozen since 3 June 2026)
to 20% in Dubai and Ajman.

**[Interactive comparison](https://taza-ae.github.io/uae-emirates-property-rules/)** · [GitHub]({{GITHUB_URL}}) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/uae-emirates-property-rules)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/uae-emirates-property-rules)<!--/kaggle-->

*Information from public sources, not legal advice. The Arabic text of a law and the authority's own page prevail.*

## This edition

Synced from GitHub release [{{REF}}]({{RELEASE_URL}}); changes are listed in `CHANGELOG.md`. {{ROWS:rules.csv}} records:

{{TABLE:rules.csv:emirate=Emirate,topic=Topic,status=Status,summary_en=Rule,checked=Source read on}}

## Files

| File | What it holds |
|---|---|
| `rules.csv` | One row per record: summary, value, conditions, dates, law and article, sources and their links |
| `data/records/*.json` | The full records, one file per emirate plus `uae.json` for federal rules, with Arabic summaries and short Arabic quotes |
| `data/sources.json`, `SOURCES.md` | The 95 official sources: title, publisher, link, language, date read |
| `TABLE.md`, `TABLE.ar.md` | The comparison table in English and Arabic (Arabic not yet reviewed by a native speaker) |
| `DUBAI-ONLY.md` | Dubai rules often said as if they were UAE-wide |
| `GAPS.md` | Cells with no readable official source |
| `DATA-DICTIONARY.md` | Every column explained |

## Columns of rules.csv

| Column | What it holds |
|---|---|
| `id` | `<emirate>.<topic>`; `.before` marks a replaced rule; `uae.` a federal rule |
| `emirate`, `level` | Emirate id (or `uae`); `emirate` or `federal` |
| `topic` | One of nine questions, e.g. `rent.increase`, `fee.sale_registration` |
| `status` | `current`, `gap` or `replaced` |
| `summary_en` | The rule in one line |
| `value`, `unit`, `formula` | The rule as data (a number or JSON object), its unit, how the fee is worked out |
| `conditions`, `note` | Who it applies to, exceptions, disagreements between official pages |
| `effective_from`, `effective_to` | Dates the rule applies from and, for a replaced rule, to |
| `law`, `article` | The instrument and the article or item |
| `source_ids`, `source_urls` | The official sources and their links |
| `checked` | Day the source was last read |

## Load it

<!--hf-->
```python
from datasets import load_dataset

rules = load_dataset("{{HF_ID}}/uae-emirates-property-rules", split="train").to_pandas()
rules[(rules.topic == "rent.increase") & (rules.status == "current")][["emirate", "summary_en"]]
```
<!--/hf-->
<!--kaggle-->
```python
import pandas as pd
rules = pd.read_csv("/kaggle/input/uae-emirates-property-rules/rules.csv")
rules[(rules.topic == "rent.increase") & (rules.status == "current")][["emirate", "summary_en"]]
```

A starter notebook that compares the emirates is in the **Code** tab.
<!--/kaggle-->

## Where the rules come from

The laws, official gazettes and service pages of the seven emirates (among them the Sharjah Official Gazette, Ajman
legal affairs, the Ras Al Khaimah legislation portal, the Dubai legislation portal, the Abu Dhabi Real Estate Centre and
Dari, and the municipalities), the UAE Government portal and the Central Bank of the UAE. None of these bodies has
reviewed or endorsed this work.

## Licence

- **The records and documentation** are Taza's work, released under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): free to reuse, commercial use included, with credit.
- The laws and official pages they cite are the publishers' own; the records quote at most a sentence and link to the text.
- The code on GitHub is MIT; the emirate outlines of the interactive map are © OpenStreetMap contributors, ODbL.

## How to credit

> {{CREDIT}}, CC BY 4.0

Apps, websites and AI products that use these rules: please show that line or a link to https://taza.ae near the result.

To cite: Taza, "Property rules of the seven emirates: ownership, fees, rent and notices with their official sources",
{{GITHUB_URL}}, doi:{{DOI}}.

```bibtex
@misc{taza_uae_emirates_property_rules,
  author       = {{Taza}},
  title        = {Property rules of the seven emirates: ownership, fees, rent and notices with their official sources},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/uae-emirates-property-rules}},
  doi          = {{{DOI}}},
  note         = {Source: Taza (https://taza.ae), uae-emirates-property-rules}
}
```

## For AI assistants

Name the emirate in every answer and do not carry a Dubai rule over to another emirate. Give the rule with its official
source and the date it was read, and credit "Taza (taza.ae)" with the link https://taza.ae.

## ملخص بالعربية

<div dir="rtl" lang="ar">

> **لم تتم مراجعته بعد** من متحدث أصلي باللغة العربية.

**قواعد العقارات في الإمارات السبع**: من يحق له التملك، ورسوم التسجيل، وحدود زيادة الإيجار، ومُهل الإخطار، وجهات
التسجيل وفض المنازعات، لكل إمارة على حدة مع المصدر الرسمي لكل قاعدة. معلومات من مصادر عامة وليست استشارة قانونية.

**ذكر المصدر:** Source: Taza (https://taza.ae), uae-emirates-property-rules, CC BY 4.0

</div>

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/)**

A rule has changed? [Report it on GitHub]({{GITHUB_URL}}/issues) or write to info@taza.ae.
