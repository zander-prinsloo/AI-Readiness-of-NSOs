"""Tests for the draft global NSO AI-readiness scorer."""

import pytest

from score_survey import score_responses


def test_score_excludes_gateway_and_non_substantive_responses() -> None:
    result = score_responses(
        {
            "G1": "Production use",
            "G2": "Both enterprise-provided and personal or otherwise unapproved tools",
            "Q1": "Established",
            "Q2": "Unknown",
            "Q3": "Not applicable",
            "Q8": "Advanced or systematic",
        }
    )

    assert result["overall_score"] == 2.5
    assert result["substantive_item_count"] == 2
    assert result["item_scores"]["Q2"] is None
    assert result["item_scores"]["Q3"] is None
    assert result["gateway_profile"]["G1"] == "Production use"
    assert "G2" in result["gateway_profile"]


def test_score_reports_pillar_profiles_with_sparse_data() -> None:
    result = score_responses({"Q1": "Not in place", "Q8": "Advanced or systematic"})

    assert result["pillar_scores"] == {"institutional": 0.0, "data_products": 3.0}
    assert result["overall_score"] == 1.5


def test_score_rejects_unknown_response_code() -> None:
    with pytest.raises(ValueError, match="Invalid response for Q4"):
        score_responses({"Q4": "Sometimes"})


def test_score_requires_substantive_response() -> None:
    with pytest.raises(ValueError, match="At least one substantive"):
        score_responses({"G1": "No current or planned activity", "Q12": "Not applicable"})