"""Tests for the draft global NSO AI-readiness scorer."""

import pytest

from score_survey import PILLAR_ITEMS, SCORED_ITEMS, SURVEY_CONTRACT, score_responses


def test_executable_contract_defines_scored_items_and_pillars() -> None:
    assert tuple(SURVEY_CONTRACT["items"]) == SCORED_ITEMS
    assert set(SCORED_ITEMS) == {
        item_id for item_ids in PILLAR_ITEMS.values() for item_id in item_ids
    }


def test_score_excludes_gateway_and_non_substantive_responses() -> None:
    result = score_responses(
        {
            "G1": "G1-0",
            "G2": {
                "use_pattern": "G2-use-3",
                "governance": "G2-governance-2",
            },
            "Q1": "Established",
            "Q2": "Unknown",
            "Q3": "Unknown",
            "Q6": "NA",
            "Q12": "NA",
            "Q8": "Advanced or systematic",
            "product_reference": "National indicator database",
        }
    )

    assert result["overall_score"] == 2.5
    assert result["substantive_item_count"] == 2
    assert result["item_status"]["Q2"] == "unknown"
    assert result["item_status"]["Q3"] == "unknown"
    assert result["item_status"]["Q6"] == "not_applicable"
    assert result["gateway_profile"]["G1"] == "G1-0"
    assert result["gateway_profile"]["G2"]["governance"] == "G2-governance-2"
    assert result["product_reference"] == "National indicator database"


def test_score_reports_pillar_profiles_with_sparse_data() -> None:
    result = score_responses(
        {
            "Q1": "Not in place",
            "Q8": "Advanced or systematic",
            "product_reference": "National indicator database",
        }
    )

    assert result["pillar_scores"] == {"institutional": 0.0, "data_products": 3.0}
    assert result["overall_score"] == 1.5
    assert result["coverage_status"] == "partial"
    assert result["response_counts"]["missing"] == 10


def test_score_rejects_unknown_response_code() -> None:
    with pytest.raises(ValueError, match="Invalid response for Q4"):
        score_responses({"Q4": "Sometimes"})


def test_score_rejects_invalid_activity_routing() -> None:
    with pytest.raises(ValueError, match="Q12 must be Not applicable"):
        score_responses({"G1": "G1-0", "Q12": "Established"})


def test_score_requires_product_reference_for_product_items() -> None:
    with pytest.raises(ValueError, match="product_reference is required"):
        score_responses({"Q8": "Established"})


def test_score_rejects_flat_g2_profile() -> None:
    with pytest.raises(ValueError, match="G2 must contain"):
        score_responses({"G2": "G2-use-3", "Q1": "Established"})


def test_score_requires_substantive_response() -> None:
    with pytest.raises(ValueError, match="At least one substantive"):
        score_responses({"G1": "G1-0", "Q6": "NA", "Q12": "NA"})