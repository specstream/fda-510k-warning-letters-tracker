# FDA 510(k), warning letters and industry trials tracker

A Python toolkit for MedTech and pharma teams: FDA device clearances and approvals, FDA warning letters and new industry sponsored clinical trials, from datasets kept by [SpecStream](https://specstream.ai/?src=gh-fda-tracker), the live web data engine. Each row is read from FDA or ClinicalTrials.gov and carries the record's own URL.

| Dataset | Rows on December 2, 2026 | Page |
|---|---|---|
| FDA 510(k) clearances and PMA approvals since December 2, 2024: device, applicant, product code, panel, decision | 11,085 | [/data/fda-clearances](https://specstream.ai/data/fda-clearances) |
| FDA warning letters since December 3, 2024: company, recipient, issuing office, subject | 1,330 | [/data/fda-warning-letters](https://specstream.ai/data/fda-warning-letters) |
| Industry sponsored clinical trials first posted since December 2, 2024: sponsor, phase, status, conditions, enrollment | 15,263 | [/data/clinical-trials/sponsor/industry](https://specstream.ai/data/clinical-trials/sponsor/industry) |

Each recipe prints the dataset's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/fda-510k-warning-letters-tracker
cd fda-510k-warning-letters-tracker

python recipes/device_clearances.py       # no key, no install
python recipes/warning_letters.py
python recipes/industry_trials.py
```

Without a key, each prints the 10 newest rows. Narrow by panel, year, state, office, subject or condition:

```bash
python find_lists.py "fda clearances orthopedic"
#     1,059  $    52.95  /data/fda-clearances/panel/orthopedic
#       512  $    25.60  /data/fda-clearances/panel/orthopedic/year/2026

python recipes/device_clearances.py --list /data/fda-clearances/panel/orthopedic/year/2026
python recipes/warning_letters.py --list /data/fda-warning-letters/subject/drug-manufacturing/2026
python recipes/industry_trials.py --list /data/clinical-trials/condition/obesity/industry
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/device_clearances.py --rows --since 2026-11-01 --max-cents 0      # prices them, charges nothing
python recipes/device_clearances.py --rows --since 2026-11-01 --max-cents 500 --csv clearances.csv
```

## Watch competitors and accounts

```bash
python watch.py "Medtronic" "Stryker" "Boston Scientific" --max-cents 1500 --csv watch.csv
```

Each run reads the rows the three datasets added that your key has not had, and prints every clearance, warning letter and trial that names one of your companies. Run it weekly from cron. SpecStream also sends the same alerts to Slack, email, a sheet or a webhook: [specstream.ai/fda-monitor](https://specstream.ai/fda-monitor).

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/fda-clearances")                                   # rows, columns, period, last update
sample("/data/fda-clearances")                                     # the 10 newest rows, free
find_lists("fda clearances orthopedic")                            # narrower lists, with row counts
rows("/data/fda-clearances", max_cents=0)                          # prices the rows waiting, charges nothing
rows("/data/fda-clearances", max_cents=500, since="2026-11-01")    # rows up to $5, the cursor followed for you
rows("/data/fda-clearances", max_cents=500, new_only=True)         # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. Run `rows(..., new_only=True)` from cron and you have a weekly feed.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |


## Links

* FDA monitor: [specstream.ai/fda-monitor](https://specstream.ai/fda-monitor)
* All new clinical trials, every sponsor: [specstream.ai/data/clinical-trials](https://specstream.ai/data/clinical-trials)
* Every list: [specstream.ai/data](https://specstream.ai/data)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Free tools and open datasets

* Free tools: [Dataset finder](https://specstream.ai/tools/dataset-finder), [VC investor finder](https://specstream.ai/tools/vc-investor-finder)
* Open datasets with a DOI on Zenodo: [FDA warning letters, December 2024 to November 2026](https://zenodo.org/records/24814053)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
