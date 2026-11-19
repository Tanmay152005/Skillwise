from src.scoring import calculate_match


def test_everything_matched_scores_100():
    r = calculate_match(["python"], ["docker"], ["python", "docker"], 1.0)
    assert r["overall"] == 100
    assert r["skill_score"] == 100


def test_nothing_matched_scores_0():
    r = calculate_match(["python"], ["docker"], [], 0.0)
    assert r["overall"] == 0


def test_formula_with_known_numbers():
    # required: 2 skills, 1 found -> 50% skills. 0.7*50 + 0.3*20 = 41
    r = calculate_match(["a", "b"], [], ["a"], 0.2)
    assert r["skill_score"] == 50
    assert r["overall"] == 41
    assert (r["required_found"], r["required_total"]) == (1, 2)


def test_required_skill_counts_more_than_nice_to_have():
    has_required = calculate_match(["a"], ["b"], ["a"], 0.0)["overall"]
    has_nice = calculate_match(["a"], ["b"], ["b"], 0.0)["overall"]
    assert has_required > has_nice


def test_job_description_without_known_skills():
    r = calculate_match([], [], ["python"], 0.2)
    assert r["no_skills_detected"] is True
    assert r["skill_score"] is None
    assert r["overall"] == 20       # falls back to wording similarity only


def test_similarity_is_kept_between_0_and_1():
    r = calculate_match([], [], [], 1.5)
    assert r["overall"] == 100