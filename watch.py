"""Watch competitors and accounts across FDA clearances, FDA warning letters and industry clinical trials.

    SPECSTREAM_API_KEY=... python watch.py "Medtronic" "Stryker" "Boston Scientific" --max-cents 1500

Each run reads the rows each list added that your key has not had (up to --max-cents across the three lists),
and prints those that name one of your companies. Run it weekly from cron and nothing is bought twice:
a row costs 5 cents the first time your key takes it and comes again free.
"""

import argparse

from specstream_lists import SpecStreamError, rows, write_csv

LISTS = {
    "/data/fda-clearances": ("Applicant", ["Decision date", "Number", "Device name", "Applicant", "Source"]),
    "/data/fda-warning-letters": ("Company", ["Issue date", "Company", "Subject", "Source"]),
    "/data/clinical-trials/sponsor/industry": ("Sponsor", ["First posted", "NCT ID", "Sponsor", "Phase", "Title", "Source"]),
}

parser = argparse.ArgumentParser()
parser.add_argument("companies", nargs="+", help="company names, matched in any case")
parser.add_argument("--max-cents", type=int, default=1500, help="the most this run may cost across the three lists")
parser.add_argument("--csv", default="", help="write the matches to this CSV file")
args = parser.parse_args()

names = [c.lower() for c in args.companies]
budget, matches = args.max_cents, []
for page, (field, shown) in LISTS.items():
    if budget <= 0:
        break
    share = budget // (len(LISTS) - list(LISTS).index(page))
    if share < 5:
        print(f"\n{page}: skipped, --max-cents is spent")
        continue
    try:
        new = rows(page, share, new_only=True)
    except SpecStreamError as error:
        raise SystemExit(str(error)) from None
    budget -= 5 * len(new)
    hits = [r for r in new if any(n in str(r.get(field, "")).lower() for n in names)]
    print(f"\n{page}: {len(new):,} new rows, {len(hits)} name your companies")
    for r in hits:
        print("  " + " | ".join(str(r.get(c, "")) for c in shown))
        matches.append({"list": page, **r})
if args.csv and matches:
    print("\nWrote", write_csv(matches, args.csv))
