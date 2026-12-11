"""Хэсэг B — Hypothesis шинж чанарууд (calc.py-гийн толгойн тайлбар = oracle).

Ашигласан шинж чанарын төрлүүд (Лекц 13-ын каталог):
  [OUT]  гаралтын олонлог      — буцаах утга зөвшөөрөгдсөн олонлогт
  [INV]  муж / инвариант       — үр дүн тодорхой мужид, эсвэл үргэлж үнэн нөхцөл
  [ERR]  алдааны гэрээ         — спекийн мужаас гадуур оролт -> ValueError
  [MET]  метаморф              — оролтыг хувиргахад гаралтын хамаарал хадгалагдана
  [MON]  монотон               — оролт өсөхөд гаралт буурахгүй
"""
import math

import pytest
from hypothesis import example, given, strategies as st

import calc

# ---------------------------------------------------------------- стратеги
valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)
scores_list = st.lists(valid_score, min_size=1, max_size=30)

# total_score-ийн талбар бүрийн СПЕКИЙН муж
SPEC = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}


def in_range(field):
    lo, hi = SPEC[field]
    return st.one_of(st.integers(lo, hi), st.floats(lo, hi, allow_nan=False))


def out_of_range(field):
    """Спекийн мужаас ГАДУУР — доод БА дээд талаас (заагийн яг дэргэд ч мөн)."""
    lo, hi = SPEC[field]
    return st.one_of(
        st.integers(max_value=lo - 1),
        st.floats(max_value=lo, exclude_max=True, allow_nan=False, allow_infinity=False),
        st.integers(min_value=hi + 1),
        st.floats(min_value=hi, exclude_min=True, allow_nan=False, allow_infinity=False),
    )


def total_kwargs_with_bad(field):
    """НЭГ талбар мужаас гадуур, бусад нь спекийн мужид."""
    return st.fixed_dictionaries(
        {f: (out_of_range(f) if f == field else in_range(f)) for f in SPEC}
    )


# ================================================================ letter_grade
@given(score=valid_score)
def test_letter_grade_in_valid_set(score):  # [OUT]
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):  # [MON]
    order = "FDCBA"
    lo, hi = sorted((a, b))
    assert order.index(calc.letter_grade(lo)) <= order.index(calc.letter_grade(hi))


@given(score=st.one_of(
    st.floats(max_value=0, exclude_max=True, allow_nan=False),
    st.floats(min_value=100, exclude_min=True, allow_nan=False),
))
def test_letter_grade_rejects_out_of_range(score):  # [ERR]
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ================================================================ gpa
@given(scores=scores_list)
def test_gpa_in_range(scores):  # [INV]
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=scores_list, data=st.data())
def test_gpa_permutation_invariant(scores, data):  # [MET]
    shuffled = data.draw(st.permutations(scores))
    assert math.isclose(calc.gpa(scores), calc.gpa(shuffled))


@given(scores=scores_list)
def test_gpa_duplicate_invariant(scores):  # [MET] жагсаалтыг давхардуулахад голч өөрчлөгдөхгүй
    assert math.isclose(calc.gpa(scores), calc.gpa(scores + scores))


@given(scores=st.lists(valid_score, max_size=0))
def test_gpa_empty_raises(scores):  # [ERR]
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ================================================================ scholarship
gpa_val = st.floats(min_value=0, max_value=4, allow_nan=False)
credits = st.integers(min_value=0, max_value=40)


@given(g=gpa_val, c=credits, v=st.booleans())
def test_scholarship_output_set(g, c, v):  # [OUT]
    assert calc.scholarship(g, c, v) in {0, 50, 70, 100}


@given(g=gpa_val, c=credits)
def test_scholarship_violation_is_zero(g, c):  # [INV]
    assert calc.scholarship(g, c, True) == 0


@given(g1=gpa_val, g2=gpa_val, c=credits)
def test_scholarship_monotonic_in_gpa(g1, g2, c):  # [MON]
    lo, hi = sorted((g1, g2))
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


@given(
    g=st.one_of(st.floats(max_value=0, exclude_max=True, allow_nan=False),
                st.floats(min_value=4, exclude_min=True, allow_nan=False)),
    c=credits,
)
def test_scholarship_rejects_bad_gpa(g, c):  # [ERR]
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


@given(g=gpa_val, c=st.integers(max_value=-1))
def test_scholarship_rejects_negative_credits(g, c):  # [ERR]
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# ================================================================ total_score
@given(kw=st.fixed_dictionaries({f: in_range(f) for f in SPEC}))
def test_total_score_valid_is_sum_in_0_100(kw):  # [INV] — спекийн мужид л үүсгэсэн тул алдааг ОЛОХГҮЙ
    r = calc.total_score(**kw)
    assert math.isclose(r, sum(kw.values()))
    assert 0 <= r <= 100


@given(kw=st.fixed_dictionaries({f: in_range(f) for f in SPEC}),
       field=st.sampled_from(list(SPEC)), data=st.data())
def test_total_score_monotonic(kw, field, data):  # [MON]
    lo, hi = SPEC[field]
    bigger = data.draw(st.floats(min_value=kw[field], max_value=hi, allow_nan=False))
    assert calc.total_score(**kw) <= calc.total_score(**{**kw, field: bigger})


# --- [ERR] алдааны гэрээ ТАЛБАР БҮРД: нэг талбар мужаас гадуур, бусад нь мужид
@given(kw=total_kwargs_with_bad("att"))
def test_total_score_rejects_bad_att(kw):
    with pytest.raises(ValueError):
        calc.total_score(**kw)


@given(kw=total_kwargs_with_bad("lab").filter(lambda d: d["lab"] < 0))
def test_total_score_rejects_negative_lab(kw):
    # xfail тест анхны сөрөг жишээн дээр зогсдог тул lab-ийн ДООД заагийг тусад нь баталгаажуулна
    with pytest.raises(ValueError):
        calc.total_score(**kw)


@pytest.mark.xfail(strict=True, reason="calc.py:63 нь lab > 50 гэж шалгадаг (спек: 0-40) — lab 41..50 ValueError өгөхгүй, нийлбэр 100-аас давна")
@example(kw={"att": 0, "lab": 41, "quiz1": 0, "quiz2": 0, "exam": 0})  # Hypothesis-ийн хумисан сөрөг жишээ
@given(kw=total_kwargs_with_bad("lab"))
def test_total_score_rejects_bad_lab(kw):
    with pytest.raises(ValueError):
        calc.total_score(**kw)


@given(kw=total_kwargs_with_bad("quiz1"))
def test_total_score_rejects_bad_quiz1(kw):
    with pytest.raises(ValueError):
        calc.total_score(**kw)


@given(kw=total_kwargs_with_bad("quiz2"))
def test_total_score_rejects_bad_quiz2(kw):
    with pytest.raises(ValueError):
        calc.total_score(**kw)


@given(kw=total_kwargs_with_bad("exam"))
def test_total_score_rejects_bad_exam(kw):
    with pytest.raises(ValueError):
        calc.total_score(**kw)
