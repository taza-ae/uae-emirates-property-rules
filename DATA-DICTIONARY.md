# Data dictionary

## rules.csv

One row per record. Generated from `data/records/*.json` by `tools/build.py`.

| Column | Type | What it holds |
|---|---|---|
| `id` | text | Record id: `<emirate>.<topic>`, with `.before` for a replaced rule; federal rules start with `uae.` |
| `emirate` | text | `abu_dhabi`, `dubai`, `sharjah`, `ajman`, `umm_al_quwain`, `ras_al_khaimah`, `fujairah`, or `uae` for a federal rule |
| `level` | text | `emirate` (the emirate's own law or authority) or `federal` (UAE-wide) |
| `topic` | text | One of the nine questions (see below), or a `fed.` topic for a federal rule |
| `status` | text | `current` (in force when read), `gap` (no readable official source found) or `replaced` (no longer in force) |
| `summary_en` | text | The rule in one line, in our own words (at most 160 characters). The Arabic line is in the JSON records |
| `value` | JSON or text | The rule as data: a number, or a JSON object with the parts of the rule (rates, minimums, periods, who pays). Empty for a gap |
| `unit` | text | Unit of `value` where it is a single number |
| `formula` | text | How the fee is worked out, where the source gives one |
| `conditions` | text | Who and what the rule applies to, exceptions, and how sources differ |
| `effective_from` | date | First day the rule applies (`YYYY-MM-DD`, or `YYYY` where only the year is known). Empty if the source gives no date: the rule was in force when read |
| `effective_to` | date | Day a replaced rule stopped applying, where known: as a rule the day its replacement took effect |
| `law` | text | The law, decree, resolution or page that sets the rule |
| `article` | text | Article, item or section within it |
| `source_ids` | text | Ids of the official sources in `data/sources.json`, space-separated |
| `source_urls` | text | Their links, space-separated, in the same order |
| `checked` | date | Day the source was last read for this record |
| `note` | text | What else the reader should know: disagreements between official pages, scans read from the image, what was not found |

The nine topics: `own.foreigners` (who may own, and where), `fee.sale_registration`, `fee.mortgage_registration`,
`rent.increase` (at renewal), `rent.change_notice`, `rent.eviction_notice` (for the owner's reasons),
`rent.registration` (tenancy contract), `body.register` (property register), `body.disputes` (rent disputes).

## data/records/*.json

The same records with three more fields: `summary_ar` (Arabic line, not yet reviewed by a native speaker),
`effective_from_basis` (how the start date was worked out), `confidence` (`high`, `medium`, `low`: how directly the source
states the rule), and for each source `where` (article, page or item) and `quote_ar` (at most one sentence of the Arabic
text, as printed). Replaced records carry `replaced_by`. Some current records carry `replaced_note`: the earlier law
or rule they replaced, where it has no record of its own.

## data/sources.json

`title`, `short`, `publisher`, `url`, `language` (`ar` or `en`), `doc_date`, `checked`, `check` (short phrases that were
on the page when it was read; `tools/check_sources.py` reports any that disappear) and, for pages that need a search or a
file link to reach the text, `how_to_open`.
