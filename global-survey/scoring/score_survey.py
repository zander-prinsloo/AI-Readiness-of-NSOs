"""Score the draft global NSO AI-readiness survey.

The scorer is deliberately small and deterministic. It treats G1 and G2 as
profile fields, maps substantive Q1-Q12 responses to 0-3, and excludes unknown
or not-applicable responses from score denominators.
"""

from __future__ import annotations

from collections.abc import Mapping
import json
from pathlib import Path
from typing import Any


CONTRACT_PATH = Path(__file__).resolve().parents[1] / "instrument" / "response-codes.json"
with CONTRACT_PATH.open(encoding="utf-8") as contract_file:
    SURVEY_CONTRACT = json.load(contract_file)

ORDERED_RESPONSES: dict[str, int] = {
    label: int(score)
    for label, score in SURVEY_CONTRACT["ordered_scale"].items()
}
NON_SUBSTANTIVE_RESPONSES = set(SURVEY_CONTRACT["special_responses"])
SCORED_ITEMS = tuple(
    item_id
    for item_id, metadata in SURVEY_CONTRACT["items"].items()
    if metadata["score"]
)
ACTIVITY_DEPENDENT_ITEMS = {
    item_id
    for item_id, metadata in SURVEY_CONTRACT["items"].items()
    if metadata["applicability"] == "ai_activity_dependent"
}
PRODUCT_ITEMS = {
    item_id
    for item_id, metadata in SURVEY_CONTRACT["items"].items()
    if metadata["applicability"] == "product_dependent"
}
G1_CODES = SURVEY_CONTRACT["gateway"]["G1"]["options"]
G1_LABEL_TO_CODE = {label: code for code, label in G1_CODES.items()}
G2_USE_CODES = set(SURVEY_CONTRACT["gateway"]["G2"]["use_pattern"])
G2_GOVERNANCE_CODES = set(SURVEY_CONTRACT["gateway"]["G2"]["governance"])
PILLAR_ITEMS: dict[str, tuple[str, ...]] = {
    pillar: tuple(item_ids)
    for pillar, item_ids in SURVEY_CONTRACT["pillars"].items()
}


def _normalize_g1(value: object) -> str:
    if not isinstance(value, str):
        raise ValueError("G1 must be a response code or display label")
    if value in G1_CODES:
        return value
    if value in G1_LABEL_TO_CODE:
        return G1_LABEL_TO_CODE[value]
    raise ValueError(f"Invalid G1 response: {value!r}")


def _normalize_g2(value: object) -> dict[str, str]:
    if not isinstance(value, Mapping):
        raise ValueError("G2 must contain use_pattern and governance fields")
    use_pattern = value.get("use_pattern")
    governance = value.get("governance")
    if use_pattern not in G2_USE_CODES:
        raise ValueError(f"Invalid G2 use_pattern: {use_pattern!r}")
    if governance not in G2_GOVERNANCE_CODES:
        raise ValueError(f"Invalid G2 governance: {governance!r}")
    return {"use_pattern": use_pattern, "governance": governance}


def _normalize_special_response(value: object) -> str | None:
    if value in {"U", "Unknown"}:
        return "Unknown"
    if value in {"NA", "Not applicable"}:
        return "Not applicable"
    return None


def score_responses(responses: Mapping[str, object]) -> dict[str, Any]:
    """Score substantive responses and retain adoption-profile fields.

    Args:
        responses: Mapping containing optional G1/G2 gateway fields, optional
            product_reference, and any Q1-Q12 responses. G2 must contain
            `use_pattern` and `governance` codes.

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
    allowed_keys = {"G1", "G2", "product_reference", *SCORED_ITEMS}
    unexpected_keys = set(responses) - allowed_keys
    if unexpected_keys:
        raise ValueError(f"Unexpected response fields: {sorted(unexpected_keys)}")

    g1_code = _normalize_g1(responses["G1"]) if "G1" in responses else None
    g2_profile = _normalize_g2(responses["G2"]) if "G2" in responses else None
    product_reference = responses.get("product_reference")
    product_response_present = any(
        responses.get(item_id) is not None for item_id in PRODUCT_ITEMS
    )
    if product_response_present and (
        not isinstance(product_reference, str) or not product_reference.strip()
    ):
        raise ValueError("product_reference is required for Q8-Q11 responses")

    if g1_code is None and any(
        responses.get(item_id) is not None for item_id in ACTIVITY_DEPENDENT_ITEMS
    ):
        raise ValueError("G1 is required when Q6 or Q12 is provided")

    item_scores: dict[str, int | None] = {}
    item_status: dict[str, str] = {}
    response_counts = {"scored": 0, "missing": 0, "unknown": 0, "not_applicable": 0}
    substantive_scores: list[int] = []

    for item_id in SCORED_ITEMS:
        response = responses.get(item_id)
        if response is None:
            item_scores[item_id] = None
            item_status[item_id] = "missing"
            response_counts["missing"] += 1
            continue
        normalized_special = _normalize_special_response(response)
        if normalized_special == "Unknown":
            item_scores[item_id] = None
            item_status[item_id] = "unknown"
            response_counts["unknown"] += 1
            continue
        if normalized_special == "Not applicable":
            if item_id not in ACTIVITY_DEPENDENT_ITEMS:
                raise ValueError(f"{item_id} cannot be Not applicable")
            if g1_code != "G1-0":
                raise ValueError(f"{item_id} is Not applicable only when G1 is G1-0")
            item_scores[item_id] = None
            item_status[item_id] = "not_applicable"
            response_counts["not_applicable"] += 1
            continue
        if not isinstance(response, str) or response not in ORDERED_RESPONSES:
            raise ValueError(f"Invalid response for {item_id}: {response!r}")
        if item_id in ACTIVITY_DEPENDENT_ITEMS and g1_code == "G1-0":
            raise ValueError(f"{item_id} must be Not applicable when G1 is G1-0")
        item_score = ORDERED_RESPONSES[response]
        item_scores[item_id] = item_score
        item_status[item_id] = "scored"
        response_counts["scored"] += 1
        substantive_scores.append(item_score)

    if not substantive_scores:
        raise ValueError("At least one substantive Q1-Q12 response is required")

    pillar_scores: dict[str, float | None] = {}
    for pillar_name, item_ids in PILLAR_ITEMS.items():
        pillar_values = [item_scores[item_id] for item_id in item_ids]
        substantive_pillar_values = [
            value for value in pillar_values if value is not None
        ]
        pillar_scores[pillar_name] = (
            sum(substantive_pillar_values) / len(substantive_pillar_values)
            if substantive_pillar_values
            else None
        )

    return {
        "item_scores": item_scores,
        "item_status": item_status,
        "response_counts": response_counts,
        "pillar_scores": pillar_scores,
        "overall_score": sum(substantive_scores) / len(substantive_scores),
        "substantive_item_count": len(substantive_scores),
        "total_scored_items": len(SCORED_ITEMS),
        "coverage_ratio": len(substantive_scores) / len(SCORED_ITEMS),
        "coverage_status": (
            "complete" if len(substantive_scores) == len(SCORED_ITEMS) else "partial"
        ),
        "gateway_profile": {
            "G1": g1_code,
            "G2": g2_profile,
        },
        "product_reference": product_reference,
    }


if __name__ == "__main__":
    import json
    import sys

    payload = json.load(sys.stdin)
    json.dump(score_responses(payload), sys.stdout, indent=2)
    sys.stdout.write("\n")