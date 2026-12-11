"""AI 1 (Claude Opus 5.5, claude.ai) — эхний prompt-ын хариу. prompts/ai1.md-г үз."""
import pytest

import calc


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (90, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------- gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 55], 2.0),
        ([50, 40], 0.0),
    ],
)
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


# ---------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "g, credits, violation, expected",
    [
        (4.0, 20, True, 0),
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (2.99, 30, False, 0),
    ],
)
def test_scholarship_tiers(g, credits, violation, expected):
    assert calc.scholarship(g, credits, violation) == expected


@pytest.mark.parametrize("g, credits", [(-0.1, 10), (4.1, 10), (3.0, -1)])
def test_scholarship_invalid_raises(g, credits):
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, False)


# ---------------------------------------------------------------- total_score
def test_total_score_max_is_100():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_min_is_0():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0), (11, 0, 0, 0, 0),      # att
        (0, -1, 0, 0, 0),
        pytest.param(
            (0, 41, 0, 0, 0),
            marks=pytest.mark.xfail(
                strict=True,
                reason="КОД буруу: calc.py:63 lab > 50 гэж шалгадаг, спек 0-40 — нуугдсан алдаа",
            ),
            id="lab-41-hidden-bug",
        ),                                        # lab
        (0, 0, -1, 0, 0), (0, 0, 11, 0, 0),      # quiz1
        (0, 0, 0, -1, 0), (0, 0, 0, 11, 0),      # quiz2
        (0, 0, 0, 0, -1), (0, 0, 0, 0, 31),      # exam
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


# ---------------------------------------------------------------- давталт 1
# Prompt: "term-missing: calc.py Missing = 41 (gpa-ийн хоосон жагсаалтын ValueError). Үүнийг хамрах тест нэм."
def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[-1], [101], [90, 100.5]])
def test_gpa_propagates_invalid_score(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)
