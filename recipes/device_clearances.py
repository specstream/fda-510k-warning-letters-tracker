"""FDA 510(k) clearances and PMA approvals: device, applicant, product code, panel, decision and date.

    python recipes/device_clearances.py
    python recipes/device_clearances.py --list /data/fda-clearances/panel/orthopedic/year/2026
    python recipes/device_clearances.py --rows --since 2026-11-01 --max-cents 500 --csv clearances.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/fda-clearances", ["Decision date", "Number", "Pathway", "Device name", "Applicant", "Applicant country", "Product code", "Panel", "Source"])
