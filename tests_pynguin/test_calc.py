#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_71 = calc_.gpa(scores=[80.84, True])
    assert var_71 == pytest.approx(1.5, abs=0.01, rel=0.01)


def test_1():
    var_38 = calc_.scholarship(gpa_val=True, credits=1198.94, has_violation=None)
    assert var_38 == 0
    var_97 = calc_.total_score(
        att=var_38, lab=var_38, quiz1=var_38, quiz2=var_38, exam=var_38
    )
    assert var_97 == 0
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-163.77)


def test_2():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-3400.61,
            credits=complex(-429.6363, 1019.5051),
            has_violation=[4224],
        )


def test_3():
    var_38 = calc_.scholarship(gpa_val=False, credits=True, has_violation=True)
    assert var_38 == 0
    var_77 = calc_.total_score(
        att=var_38, lab=var_38, quiz1=var_38, quiz2=var_38, exam=var_38
    )
    assert var_77 == 0


def test_4():
    var_38 = calc_.scholarship(gpa_val=4, credits=3.0, has_violation=[])
    assert var_38 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=var_38, lab=(), quiz1=var_38, quiz2=[], exam=())


def test_5():
    var_38 = calc_.scholarship(gpa_val=False, credits=True, has_violation=True)
    assert var_38 == 0


def test_6():
    var_38 = calc_.scholarship(gpa_val=4, credits=3.0, has_violation=[])
    assert var_38 == 50
    var_104 = int
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_38, credits=(var_38,), has_violation=var_104)


def test_7():
    var_0 = calc_.gpa(scores={True})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_109 = calc_.scholarship(gpa_val=3.8, credits=303, has_violation=var_0)
    assert var_109 == 100
    with pytest.raises(ValueError):
        calc_.gpa(scores=set())


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"7\xf2\x0f\xc6o$\x80\xef\xb1\xfc\x0fR\xd9")


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-5676.44, has_violation=4329.81)


def test_10():
    var_38 = calc_.scholarship(gpa_val=4, credits=3.0, has_violation=[])
    assert var_38 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-389.28,
            lab={"C": 3, "F": 2, "Сорил 0-10 хооронд": True},
            quiz1=set(),
            quiz2=var_38,
            exam=var_38,
        )


def test_11():
    var_85 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.total_score(att=3.0, lab=-1889, quiz1=var_85, quiz2=[], exam=None)


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"c\x99=")


def test_13():
    var_38 = calc_.scholarship(gpa_val=True, credits=1198.94, has_violation=None)
    assert var_38 == 0


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"D\x92/\x0c\xcf\x93h\x06a\x8a\xcf\x8a\xf5O\xea\x84\x16\x19W")


def test_15():
    var_38 = calc_.scholarship(gpa_val=False, credits=True, has_violation=True)
    assert var_38 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_38, lab=148, quiz1=calc_.gpa, quiz2=var_38, exam=False
        )


def test_16():
    var_38 = calc_.scholarship(gpa_val=True, credits=1198.94, has_violation=None)
    assert var_38 == 0
    var_81 = calc_.scholarship(gpa_val=True, credits=var_38, has_violation=var_38)
    assert var_81 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_81,
            lab=False,
            quiz1=var_38,
            quiz2=1709,
            exam=complex(-752.962547, 1548.807),
        )


def test_17():
    var_38 = calc_.scholarship(gpa_val=False, credits=True, has_violation=True)
    assert var_38 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"-F\xa4D\x15\x00}")


def test_18():
    var_38 = calc_.scholarship(gpa_val=4, credits=3.0, has_violation=[])
    assert var_38 == 50


def test_19():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_109 = calc_.scholarship(gpa_val=3.8, credits=303, has_violation=var_0)
    assert var_109 == 100


def test_20():
    var_38 = calc_.scholarship(gpa_val=4, credits=3.0, has_violation=[])
    assert var_38 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=10, lab=var_38, quiz1=var_38, quiz2=var_38, exam=var_38)


def test_21():
    var_98 = calc_.scholarship(gpa_val=3.0, credits=964.86, has_violation=[])
    assert var_98 == 50


def test_22():
    var_38 = calc_.scholarship(gpa_val=True, credits=1198.94, has_violation=None)
    assert var_38 == 0
    var_101 = float
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_38, lab=var_38, quiz1=-1141, quiz2=var_38, exam=var_101
        )


def test_23():
    var_38 = calc_.scholarship(
        gpa_val=True, credits=101.66, has_violation=("", "S\tEO:OD8W6'2;4h26", 1970)
    )
    assert var_38 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_38, lab=var_38, quiz1=var_38, quiz2=True, exam=-1896.38
        )


def test_24():
    var_38 = calc_.scholarship(gpa_val=True, credits=1198.94, has_violation=None)
    assert var_38 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_38, lab=var_38, quiz1=var_38, quiz2=-2085, exam=var_38
        )


def test_25():
    var_38 = calc_.scholarship(gpa_val=True, credits=1198.94, has_violation=None)
    assert var_38 == 0
    var_90 = calc_.total_score(
        att=var_38, lab=var_38, quiz1=False, quiz2=var_38, exam=3
    )
    assert var_90 == 3
    var_108 = calc_.scholarship(gpa_val=var_90, credits=var_90, has_violation=var_38)
    assert var_108 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_90, lab=var_38, quiz1=var_38, quiz2=var_90, exam=var_108
        )
