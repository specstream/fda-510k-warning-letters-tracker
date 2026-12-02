"""New industry sponsored clinical trials on ClinicalTrials.gov: sponsor, phase, status, conditions and enrollment.

    python recipes/industry_trials.py
    python recipes/industry_trials.py --list /data/clinical-trials/condition/obesity/industry
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe("/data/clinical-trials/sponsor/industry", ["First posted", "NCT ID", "Sponsor", "Phase", "Status", "Conditions", "Enrollment", "Source"])
