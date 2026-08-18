"""Score the draft global NSO AI-readiness survey.

The scorer is deliberately small and deterministic. It treats G1 and G2 as
profile fields, maps substantive Q1-Q12 responses to 0-3, and excludes unknown
or not-applicable responses from score denominators.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any


ORDERED_RESPONSES: dict[str, int] = {
    "Not in place": 0,
    "Early or partial": 1,
    "Established": 2,
    "Advanced or systematic": 3,
}
NON_SUBSTANTIVE_RESPONSES = {"Unknown", "Not applicable"}
SCORED_ITEMS = tuple(f"Q{item_number}" for item_number in range(1, 13))
PILLAR_ITEMS: dict[str, tuple[str, ...]] = {
    "institutional": tuple(f"Q{item_number}" for item_number in range(1, 8)),
    "data_products": tuple(f"Q{item_number}" for item_number in range(8, 13)),
}


def score_responses(responses: Mapping[str, str]) -> dict[str, Any]:
    """Score substantive responses and retain adoption-profile fields.

    Args:
        responses: Mapping containing G1, G2, and any Q1-Q12 responses.

    Returns:
        A dictionary with item scores, pillar profiles, overall score, response
        coverage, and unscored gateway profile values.

    Raises:
        ValueError: If a scored item has an invalid response or if no
            substantive scored response is present.

    Example:
        >>> result = score_responses({"Q1": "Established"})
        >>> result["overall_score"]
        2.0
    """
    item_scores: dict[str, int | None] = {}
    substantive_scores: list[int] = []

    for item_id in SCORED_ITEMS:
        response = responses.get(item_id)
        if response is None or response in NON_SUBSTANTIVE_RESPONSES:
            item_scores[item_id] = None
            continue
        if response not in ORDERED_RESPONSES:
            raise ValueError(f"Invalid response for {item_id}: {response!r}")
        item_score = ORDERED_RESPONSES[response]
        item_scores[item_id] = item_score
        substantive_scores.append(item_score)

    if not substantive_scores:
        raise ValueError("At least one substantive Q1-Q12 response is required")

    pillar_scores: dict[str, float | None] = {}
    for pillar_name, item_ids in PILLAR_ITEMS.items():
        pillar_values = [item_scores[item_id] for item_id in item_ids]
        substantive_pillar_values = [value for value in pillar_values if value is not None]
        pillar_scores[pillar_name] = (
            sum(substantive_pillar_values) / len(substantive_pillar_values)
            if substantive_pillar_values
            else None
        )

    return {
        "item_scores": item_scores,
        "pillar_scores": pillar_scores,
        "overall_score": sum(substantive_scores) / len(substantive_scores),
        "substantive_item_count": len(substantive_scores),
        "total_scored_items": len(SCORED_ITEMS),
        "gateway_profile": {key: responses[key] for key in ("G1", "G2") if key in responses},
    }


if __name__ == "__main__":
    import json
    import sys

    payload = json.load(sys.stdin)
    json.dump(score_responses(payload), sys.stdout, indent=2)
    sys.stdout.write("\n")