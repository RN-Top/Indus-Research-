"""Filter text IDs to the holdout split used by the project (P23b).

Usage: python scripts/p23b_holdout_ids.py S16 S17 ...
Prints only IDs in the holdout split. Uses the same rule as
indus_workbench/data.py (holdout_split), so no list has to be stored.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from indus_workbench.data import holdout_split  # noqa: E402

for text_id in sys.argv[1:]:
    if holdout_split(text_id) == "holdout":
        print(text_id)
