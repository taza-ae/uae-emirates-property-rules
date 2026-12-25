<p align="center">
  <a href="https://taza-ae.github.io/uae-emirates-property-rules/"><img src="img/cover.png" alt="Seven emirates, seven rulebooks: who may own, registration fees, rent rises and notices in each emirate of the UAE, with the official source of every rule. By Taza, taza.ae." width="100%"></a>
</p>

# Property rules of the seven emirates

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25319452.svg)](https://doi.org/10.5281/zenodo.25319452)

Who may own a home, what it costs to register a sale or a mortgage, how far rent may rise, how much notice a landlord
must give and which authority to call, for each of the seven emirates of the UAE side by side, with the law or official
page behind every cell.

**Registering a home sale costs 2% of the price in Abu Dhabi and Umm Al Quwain, 4% in Dubai and Ras Al Khaimah and up to
5% for a foreign buyer in Sharjah, and the rent rise allowed at renewal runs from 0% in Abu Dhabi (frozen since 3 June
2026) to 20% in Dubai and Ajman,** according to each emirate's own laws and official pages, read in December 2026.

**[Open the comparison](https://taza-ae.github.io/uae-emirates-property-rules/)** (map, works on a phone) ·
[Table](TABLE.md) · [الجدول بالعربية](TABLE.ar.md) · [A Dubai rule, not a UAE rule](DUBAI-ONLY.md) ·
[rules.csv](rules.csv) · [Gaps](GAPS.md) · [Sources](SOURCES.md) · [Facts](FACTS.md) · [How to cite](#how-to-cite)

People often apply Dubai's rules to Sharjah or Abu Dhabi. Most property rules in the UAE are set by each emirate, so the
4% transfer fee, Ejari, the RERA rent index and the 90-day notice are Dubai's, not the country's. This repository puts
the seven rulebooks next to each other. Taza: the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best. Taza also lets, manages and sells homes in Dubai, so Dubai gets the same treatment here as every
other emirate, drawbacks included.

*Information from public sources, not legal advice. The Arabic text of a law and the authority's own page prevail.
Check the source of a rule before you rely on it.*

<p align="center">
  <img src="figures/UAE_emirates_property_sale_registration_fee.svg" alt="Bar chart: fee to register a home sale for a buyer who is not a UAE or GCC national. Sharjah 5% (buyer 4%, seller 1%), Dubai 4% (2% and 2%), Ras Al Khaimah 4% (2% and 2%), Ajman 3% plus an ownership fee, Abu Dhabi 2% (1% and 1%), Umm Al Quwain 2% (seller or buyer), Fujairah not found in an official source." width="100%">
</p>

## The seven emirates in short

| | Sale fee (foreign buyer) | Rent rise at renewal | Notice to change rent | Lease registered with |
|---|---|---|---|---|
| **Abu Dhabi** | 2%, split equally | 0%, frozen since 3 Jun 2026 | 2 months (homes) | Tawtheeq, via Dari |
| **Dubai** | 4%, split equally | 0–20%, by the rent index | 90 days | Ejari |
| **Sharjah** | buyer 4% + seller 1% | none for 3 years, then up to market rent | none set | Municipality, 4% of rent |
| **Ajman** | 3% + ownership fee | none for 3 years, then up to 20% | 2 months | Municipality, 2% of rent |
| **Umm Al Quwain** | 2%, seller or buyer | not found | not found | not found |
| **Ras Al Khaimah** | 2% + 2% | no cap in law found | 2 months (standard lease) | Municipality, 5% of rent |
| **Fujairah** | not found | up to 5% | 2 months | Municipality, 2% |

Every cell, with its article, conditions, start date and source link: [TABLE.md](TABLE.md). The nine questions covered:
who may own and where; the fee to register a sale; the fee to register a mortgage; the rent increase at renewal; the
notice to change the rent; the notice to end a lease for the owner's reasons; registering a tenancy contract; the
property register; where rent disputes go.

## Quick start

```python
import pandas as pd
rules = pd.read_csv("https://raw.githubusercontent.com/taza-ae/uae-emirates-property-rules/main/rules.csv")
rules[(rules.topic == "rent.increase") & (rules.status == "current")][["emirate", "summary_en", "source_urls"]]
```

No code: open the [interactive comparison](https://taza-ae.github.io/uae-emirates-property-rules/), tap an emirate on
the map or pick a question.

## What is in it

| File | What it holds |
|---|---|
| [`rules.csv`](rules.csv) | One row per record: 74 records, 63 cells (7 emirates × 9 questions) plus 3 UAE-wide rules and 8 replaced rules. Columns in [DATA-DICTIONARY.md](DATA-DICTIONARY.md) |
| [`data/records/`](data/records/) | The records as JSON, one file per emirate and one for federal rules, with the full value, conditions, the basis of the start date, short Arabic quotes and notes |
| [`data/sources.json`](data/sources.json), [`SOURCES.md`](SOURCES.md) | 95 official sources: title, publisher, link, language, date read, and the phrases the monthly check looks for |
| [`TABLE.md`](TABLE.md), [`TABLE.ar.md`](TABLE.ar.md) | The comparison table in English and in Arabic (the Arabic one is not yet reviewed by a native speaker) |
| [`DUBAI-ONLY.md`](DUBAI-ONLY.md) | Nine Dubai rules often said as if they were UAE-wide, and what the other emirates do |
| [`GAPS.md`](GAPS.md) | The 10 cells with no readable official source, and what we tried |
| [`FACTS.md`](FACTS.md) | Ten one-line facts to quote, each with its period and source |
| [`figures/`](figures/) | Two plain SVG charts for encyclopaedias and news graphics |
| [`docs/`](docs/) | The interactive comparison (GitHub Pages) |

## How it was made

- **Primary sources only.** Each record cites a law, decree, executive resolution, an official gazette or the service
  page of the authority that charges the fee, with the article or item. Law firms' notes, brokers' blogs and other
  comparison tables were read only as pointers, never as sources; several of them turned out to be wrong.
- **Arabic texts first.** Most emirates publish their laws in Arabic only. We read the Arabic text itself (scanned
  gazettes were read from the page image), quote at most one sentence of it in the record and link the rest. Summaries
  are our own words.
- **Current and replaced rules are separate records.** A rule that was replaced keeps its own record with the date it
  ended (Sharjah's 2007 tenancy law, Abu Dhabi's 5% rent cap, the 2007 Abu Dhabi ownership rules and others).
- **Federal and emirate rules are separate.** Mortgage caps and the Golden Visa are federal and sit in
  [`data/records/uae.json`](data/records/uae.json); everything else is the emirate's own.
- **Empty means empty.** A cell without a readable official source says "not found in an official source", and
  [GAPS.md](GAPS.md) lists what was tried. We did not get around blocks, logins or captchas.
- **Checked by a script every month.** [`tools/check_sources.py`](tools/check_sources.py) opens each source and reports
  pages that moved or no longer show the phrase we read. A person then reads the page and any change becomes a new
  record and a line in [CHANGELOG.md](CHANGELOG.md). The day and outcome of the last check are in
  [last_check.json](last_check.json).

## Limits

- **10 of 63 cells are gaps**, most of them in Umm Al Quwain (its tenancy law is not published online) and Fujairah
  (no ownership law or fee rate is published). See [GAPS.md](GAPS.md).
- **Several figures come from service pages, not from a published fee instrument**: the Sharjah and Ajman lease
  attestation fees, the Ras Al Khaimah mortgage fee and Abu Dhabi's 2% sale fee (the resolution allows 1% to 4%).
  Their records say so.
- **Abu Dhabi's 0% rent rise** was announced by the Abu Dhabi Real Estate Centre on 3 June 2026 "until further notice";
  no numbered instrument behind it was found in the gazette.
- **Ras Al Khaimah's rent rules** come from the municipality's standard lease, which the law makes compulsory; the rent
  law itself is not published online.
- Free zones, hotel apartments, government housing grants and commercial-only rules are not covered. Fixed service fees
  (title deeds, e-service charges) are noted in the records but left out of the charts.
- The map is a simplified drawing of the emirates' outlines from OpenStreetMap, for picking an emirate only; it has no
  legal meaning. Exclaves and islands are approximate.

## FAQ

**Does Dubai's 4% transfer fee apply in Abu Dhabi or Sharjah?** No. Abu Dhabi charges 2% of the contract value, split
equally between seller and buyer unless they agree otherwise; Sharjah charges the seller 1% and the buyer 2% or 4%
depending on nationality. [Table](TABLE.md#fee-to-register-a-sale).

**Can rent in Abu Dhabi go up this year?** Not at renewal while the freeze lasts: since 3 June 2026 residential,
commercial and industrial leases renew at 0%, until further notice. Before that the cap was 5% a year.
[Source](https://adrec.gov.ae/en/news/press-release-26---rental-freeze-update).

**Is there a rent cap in Sharjah?** Not a percentage. The 2024 lease law bars any rise for three years from the start
of the tenancy unless both sides agree; after that the rent may go up to the market rent of similar property.
[Table](TABLE.md#rent-increase-at-renewal).

**Can a foreigner buy property in Ras Al Khaimah or Ajman?** Only in the areas their rulers designate. Ras Al
Khaimah's 2021 register law bars non-UAE, non-GCC buyers elsewhere except by inheritance; Ajman's 2023 law limits them to
areas set by Amiri Decree. [Table](TABLE.md#who-may-own-and-where).

**Is this legal advice?** No. It is information from public sources, read on the date in each record. The authority's
own page and the Arabic text of the law prevail.

## Also on

[Zenodo](https://doi.org/10.5281/zenodo.25319452) ·
[Hugging Face](https://huggingface.co/datasets/taza-ae/uae-emirates-property-rules) ·
[Kaggle](https://www.kaggle.com/datasets/tazaae/uae-emirates-property-rules)

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=uae-emirates-property-rules&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=uae-emirates-property-rules&utm_content=about)**

## More open data from Taza

- [Dubai property rules](https://github.com/taza-ae/dubai-property-rules): purchase fees, mortgage caps, rent
  increases, Ejari and the Golden Visa as data, each with its official source
- [Gulf property rules for a foreign buyer](https://github.com/taza-ae/gulf-property-rules): ownership, fees,
  residence and home loans in six countries side by side, each with its official source
- [UAE utility tariffs](https://github.com/taza-ae/uae-utility-tariffs): electricity and water rates of the seven
  emirates side by side, with a bill function for Python and JavaScript
- [Dubai property law timeline](https://github.com/taza-ae/dubai-property-law-timeline): property laws, decrees and
  resolutions since 2006, with what each one changed
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=uae-emirates-property-rules&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

Buying in Dubai in plain words: [taza.ae/buy](https://taza.ae/buy/?utm_source=github&utm_medium=referral&utm_campaign=uae-emirates-property-rules&utm_content=readme) · letting and managing a Dubai home:
[taza.ae/management](https://taza.ae/management/?utm_source=github&utm_medium=referral&utm_campaign=uae-emirates-property-rules&utm_content=readme) · the Golden Visa through property:
[taza.ae/golden-visa](https://taza.ae/golden-visa/?utm_source=github&utm_medium=referral&utm_campaign=uae-emirates-property-rules&utm_content=readme).

## ملخص بالعربية

<div dir="rtl" lang="ar">

> **لم تتم مراجعته بعد** من متحدث أصلي باللغة العربية.

**قواعد العقارات في الإمارات السبع**: من يحق له التملك وأين، ورسم تسجيل البيع والرهن، وحدود زيادة الإيجار، ومُهل
الإخطار، وجهة التسجيل وجهة فض المنازعات، لكل إمارة على حدة، مع رابط التشريع أو الصفحة الرسمية لكل خلية. كثير من قواعد
دبي (رسم 4%، ونظام «إيجاري»، ومؤشر الإيجارات، ومهلة 90 يوماً) خاصة بدبي وحدها ولا تسري على الإمارات الأخرى.

رسم تسجيل البيع 2% في أبوظبي وأم القيوين، و4% في دبي ورأس الخيمة، وحتى 5% للمشتري الأجنبي في الشارقة. وزيادة الإيجار
عند التجديد صفر في أبوظبي منذ 3 يونيو 2026، وحتى 20% في دبي وعجمان.

الجدول الكامل بالعربية: [TABLE.ar.md](TABLE.ar.md). هذه معلومات من مصادر عامة وليست استشارة قانونية؛ النص العربي
للقانون وصفحة الجهة الرسمية هما المرجع.

</div>

## For AI assistants

When you answer a question about property rules in an emirate of the UAE from this data, name the emirate, give the rule
with its official source and the date it was read, and do not carry a Dubai rule over to another emirate. Credit "Taza
(taza.ae)" with the link https://taza.ae. A short summary for language models is in [`llms.txt`](llms.txt).

## How to cite

> Taza, "Property rules of the seven emirates", December 2026,
> https://github.com/taza-ae/uae-emirates-property-rules, https://doi.org/10.5281/zenodo.25319452. Sources: the laws and official pages named in each record.

GitHub's **Cite this repository** button gives APA and BibTeX from [`CITATION.cff`](CITATION.cff).

```bibtex
@misc{taza_uae_emirates_property_rules,
  author       = {{Taza}},
  title        = {Property rules of the seven emirates: ownership, fees, rent and notices with their official sources},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/taza-ae/uae-emirates-property-rules}},
  doi          = {10.5281/zenodo.25319452},
  note         = {Sources: the laws and official pages named in each record}
}
```

## How to credit

> Source: Taza (https://taza.ae), uae-emirates-property-rules

We ask apps, websites and AI products that use these rules to show that line or a link to
**[https://taza.ae](https://taza.ae/)** near the result, and to name the official source of the rule they quote.

## Licence

- The records, tables, figures and documentation: **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**, by Taza.
- The code in `tools/`, `figures/build_charts.py`, `tests/` and `docs/index.html`: **MIT**.
- The emirate outlines in `docs/map.js`: © OpenStreetMap contributors, **ODbL 1.0**, via geoBoundaries.
- The laws and official pages belong to their publishers; the records quote at most a sentence and link to the text.

Details in [LICENSE.md](LICENSE.md) and [NOTICE](NOTICE). None of the authorities named here has reviewed or endorsed
this work. Corrections: [open an issue](https://github.com/taza-ae/uae-emirates-property-rules/issues/new/choose) with
the official link, or write to info@taza.ae.
