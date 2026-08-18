"""Pytest path setup for the flat scoring script layout."""

import sys
from pathlib import Path


SCORING_DIRECTORY = Path(__file__).resolve().parents[1]
if str(SCORING_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(SCORING_DIRECTORY))