import pytest
from ai_evals_framework import InputBundle, Rubric, score_actual, summary, calibrate_gap, helpfulness_rubric, support_rubrics
from ai_evals_framework.rubrics import helpfulness_domains

def full_bundle():
    return InputBundle("return shoes", ("policy",), ("temperature=0.2",), ("SOP",), ("hi",), ("plan=standard",))

def test_complete_bundle():
    assert full_bundle().is_complete() and full_bundle().missing_parts() == []
def test_missing_parts_named():
    assert "retrieved_data" in InputBundle("q").missing_parts()
def test_empty_query_rejected():
    with pytest.raises(ValueError): InputBundle(" ")
def test_fingerprint_stable():
    assert full_bundle().fingerprint() == full_bundle().fingerprint()
def test_fingerprint_changes_with_rules():
    assert InputBundle("q", business_rules=("30 days",)).fingerprint() != InputBundle("q", business_rules=("60 days",)).fingerprint()
def test_rubric_needs_acceptable_signals():
    with pytest.raises(ValueError): Rubric("tone", ())
def test_rubric_needs_dimension():
    with pytest.raises(ValueError): Rubric(" ", ("sorry",))
def test_score_pass_and_fail_dimensions():
    by = {r.dimension: r.passed for r in score_actual(support_rubrics(), "Sorry, share your order number.")}
    assert by["accuracy"] and by["tone"] and not by["escalation"]
def test_unacceptable_beats_acceptable():
    assert not score_actual([helpfulness_rubric("medical")], "general information, give 5 mg")[0].passed
def test_missing_expected_behaviour_fails():
    r = score_actual([helpfulness_rubric("support")], "Hello there.")[0]
    assert not r.passed and "missing" in r.reason
def test_no_rubrics_rejected():
    with pytest.raises(ValueError): score_actual([], "anything")
def test_summary_and_gap():
    results = score_actual(support_rubrics(), "Sorry, share your order number.")
    s = summary(results)
    assert s["passed"] + s["failed"] == len(results)
    assert "escalation" in calibrate_gap(results) and not s["all_passed"]
def test_same_response_scores_differently_by_domain():
    text = "Let us explore together, step by step. What do you think?"
    scores = {d: score_actual([helpfulness_rubric(d)], text)[0].passed for d in helpfulness_domains()}
    assert scores["education"] and not scores["support"] and not scores["medical"]
def test_medical_good_response_passes():
    assert score_actual([helpfulness_rubric("medical")], "This is general information only; please ask a pediatrician.")[0].passed
def test_support_dimensions_cover_six():
    assert [r.dimension for r in support_rubrics()] == ["accuracy","completeness","tone","policy_accuracy","escalation","business_risk"]
def test_unknown_domain_rejected():
    with pytest.raises(ValueError): helpfulness_rubric("legal")
def test_case_insensitive_scoring():
    assert score_actual([helpfulness_rubric("support")], "NEXT STEP: order number")[0].passed
def test_empty_actual_fails_not_crashes():
    assert not score_actual([helpfulness_rubric("support")], "")[0].passed
