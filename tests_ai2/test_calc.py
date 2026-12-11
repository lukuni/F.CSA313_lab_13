
import pytest

from calc import letter_grade, gpa, scholarship, total_score


# ==========================================
# 1. letter_grade() тестүүд
# ==========================================

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_invalid_scores(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ==========================================
# 2. gpa() тестүүд
# ==========================================

@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 90, 90], 4.0),
    ],
)
def test_gpa_calculation(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -5],
        [90, 105],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ==========================================
# 3. scholarship() тестүүд
# ==========================================

@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),
        (3.39, 15, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (0, 0, False, 0),
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
    ],
)
def test_scholarship_rules(
    gpa_val, credits, violation, expected
):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 15),
        (4.01, 15),
        (-1, 0),
        (5, 20),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# ==========================================
# 4. total_score() тестүүд
# ==========================================

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 10, 0, 20),
        (0, 0, 0, 0, 30, 30),
        (5, 20, 5, 5, 15, 50),
    ],
)
def test_total_score_calculation(
    att, lab, quiz1, quiz2, exam, expected
):
    result = total_score(att, lab, quiz1, quiz2, exam)

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 41, 5, 5, 15, marks=pytest.mark.xfail(strict=True,
                     reason="КОД буруу: calc.py:63 lab > 50 гэж шалгадаг, спек 0-40 — нуугдсан алдаа"), id="lab-41-hidden-bug"),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


# ==========================================
# 5. Regression / зориудын алдаа илрүүлэх
# ==========================================

def test_total_score_maximum_is_100():
    result = total_score(10, 40, 10, 10, 30)
    assert result == 100


@pytest.mark.xfail(strict=True, reason="КОД буруу: calc.py:63 lab > 50 гэж шалгадаг, спек 0-40 — нуугдсан алдаа")
def test_total_score_lab_maximum_is_40():
    with pytest.raises(ValueError):
        total_score(10, 41, 10, 10, 30)


def test_total_score_never_exceeds_100():
    result = total_score(10, 40, 10, 10, 30)
    assert result <= 100


# ---------------------------------------------------------------- давталт 1 (ChatGPT)



# ==========================================
# 1. letter_grade() — заагийн нарийвчилсан шалгалт
# ==========================================

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (0.01, "F"),
        (59.98, "F"),
        (59.99, "F"),
        (60, "D"),
        (60.01, "D"),
        (69.99, "D"),
        (70, "C"),
        (70.01, "C"),
        (79.99, "C"),
        (80, "B"),
        (80.01, "B"),
        (89.99, "B"),
        (90, "A"),
        (90.01, "A"),
        (99.99, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_precise_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.001, 100.001])
def test_letter_grade_just_outside_boundaries(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ==========================================
# 2. gpa() — голчийн инвариант
# ==========================================

@pytest.mark.parametrize(
    "scores",
    [
        [100, 100, 100],
        [0, 0, 0],
        [90, 80, 70, 60, 0],
        [59.99, 60, 69.99, 70, 79.99, 80, 89.99, 90],
    ],
)
def test_gpa_always_between_zero_and_four(scores):
    result = gpa(scores)
    assert 0 <= result <= 4


def test_gpa_order_does_not_change_result():
    scores = [95, 85, 75, 65, 55]

    assert gpa(scores) == pytest.approx(
        gpa(list(reversed(scores)))
    )


def test_gpa_duplicate_scores_do_not_change_average():
    # ЗАСВАР (AI буруу): gpa([90,90,80])=3.67 != 3.5 — жагсаалтыг БҮТНЭЭР нь давхардуулна
    assert gpa([90, 80, 90, 80]) == pytest.approx(
        gpa([90, 80])
    )


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([90, 80], 3.5),
        ([80, 90], 3.5),
        ([70, 70, 70], 2.0),
        ([60, 60, 60], 1.0),
        ([59.99, 59.99], 0.0),
    ],
)
def test_gpa_exact_grade_point_mapping(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


# ==========================================
# 3. scholarship() — нөхцөлүүдийн зааг
# ==========================================

@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.8, 15, 100),
        (3.8, 14.99, 70),
        (3.79, 15, 70),
        (3.4, 12, 70),
        (3.4, 11.99, 50),
        (3.39, 12, 50),
        (3.0, 0, 50),
        (2.99, 30, 0),
        (0, 0, 0),
        (4.0, 100, 100),
    ],
)
def test_scholarship_precise_thresholds(
    gpa_val, credits, expected
):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (3.8, 15),
        (4.0, 20),
        (3.4, 12),
        (3.0, 0),
        (2.0, 20),
    ],
)
def test_violation_always_cancels_scholarship(
    gpa_val, credits
):
    assert scholarship(gpa_val, credits, True) == 0


def test_scholarship_credit_threshold_is_independent():
    assert scholarship(3.8, 14, False) == 70
    assert scholarship(3.8, 15, False) == 100


def test_scholarship_gpa_threshold_is_independent():
    assert scholarship(3.79, 15, False) == 70
    assert scholarship(3.8, 15, False) == 100


def test_scholarship_result_is_valid_amount():
    for gpa_val in [0, 2.9, 3.0, 3.4, 3.8, 4.0]:
        for credits in [0, 11, 12, 14, 15, 30]:
            result = scholarship(gpa_val, credits, False)
            assert result in (0, 50, 70, 100)


# ==========================================
# 4. total_score() — лабораторийн алдааг илрүүлэх
# ==========================================

@pytest.mark.parametrize(
    "lab",
    [40.01, 41, 45, 49.99, 50],
)
@pytest.mark.xfail(strict=True, reason="КОД буруу: calc.py:63 lab > 50 гэж шалгадаг, спек 0-40 — нуугдсан алдаа")
def test_lab_above_40_must_raise_error(lab):
    with pytest.raises(ValueError):
        total_score(5, lab, 5, 5, 15)


@pytest.mark.parametrize(
    "lab",
    [0, 0.01, 20, 39.99, 40],
)
def test_lab_valid_boundary_values(lab):
    result = total_score(5, lab, 5, 5, 15)
    assert result == pytest.approx(30 + lab)  # ЗАСВАР (AI буруу): float-ыг == -аар харьцуулсан


# ==========================================
# 5. total_score() — нийлбэрийн инвариант
# ==========================================

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (10, 40, 0, 0, 0),
        (0, 0, 10, 10, 30),
        (5, 20, 5, 5, 15),
        (10, 0, 10, 10, 30),
        (0, 40, 10, 10, 30),
    ],
)
def test_total_score_is_sum_of_components(
    att, lab, quiz1, quiz2, exam
):
    expected = att + lab + quiz1 + quiz2 + exam

    assert total_score(att, lab, quiz1, quiz2, exam) == expected


def test_total_score_maximum_is_exactly_100():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_minimum_is_exactly_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_never_exceeds_100_for_valid_inputs():
    result = total_score(10, 40, 10, 10, 30)
    assert result <= 100


# ==========================================
# 6. total_score() — бүх бүрэлдэхүүний зааг
# ==========================================

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (10.01, 20, 5, 5, 15),
        pytest.param(5, 40.01, 5, 5, 15, marks=pytest.mark.xfail(strict=True,
                     reason="КОД буруу: calc.py:63 lab > 50 гэж шалгадаг, спек 0-40 — нуугдсан алдаа"), id="lab-40.01-hidden-bug"),
        (5, 20, 10.01, 5, 15),
        (5, 20, 5, 10.01, 15),
        (5, 20, 5, 5, 30.01),
        (-0.01, 20, 5, 5, 15),
        (5, -0.01, 5, 5, 15),
        (5, 20, -0.01, 5, 15),
        (5, 20, 5, -0.01, 15),
        (5, 20, 5, 5, -0.01),
    ],
)
def test_total_score_rejects_just_outside_limits(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)
