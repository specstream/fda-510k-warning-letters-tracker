"""FDA warning letters: company, recipient, issuing office, subject and the letter.

    python recipes/warning_letters.py
    python recipes/warning_letters.py --list /data/fda-warning-letters/subject/drug-manufacturing/2026
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/fda-warning-letters", ["Issue date", "Company", "Country", "Recipient title", "Issuing office", "Subject", "Source"])
