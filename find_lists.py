"""Find SpecStream lists by words, with their row counts and prices. Free, no key.

    python find_lists.py "fda clearances orthopedic"
"""

import sys

from specstream_lists import find_lists

query = " ".join(sys.argv[1:]) or "fda clearances"
for found in find_lists(query, limit=15):
    print(f"{found['rows']:>9,}  ${found['price_usd']:>9,.2f}  {found['page']}")
print("\nRead one with any recipe: --list <path>. Every path is also a page at https://specstream.ai<path>")
