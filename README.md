# Лаборатори №13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

**Овог нэр:** Ч.Оюумаа
**Оюутны код:** B232270133

```text
$ python3 --version
Python 3.14.4

$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Орчин: Windows 11 + WSL2 (Ubuntu 26.04.1 LTS). Бай: `calc.py` — лабын турш өөрчлөгдөөгүй (`git diff Starter HEAD -- calc.py` хоосон).
README-ийн тоо бүр `results/` хавтсын текст/JSON файлаас авсан; хамралтыг `python covpct.py results/cov-*.json`-оор салгасан.

**AI ашиглалт:** Hypothesis-ийн шинж чанарууд ба AI 1-ийн тестийг Claude-ийн тусламжтай бэлдсэн, AI 2-ын тестийг ChatGPT бичсэн. Бүх командыг өөрийн машин дээр ажиллуулж, гаралтыг `results/`-д хадгалсан.

**Нуугдсан алдаа:** `calc.py:63` нь `lab > 50` гэж шалгадаг, харин спецификаци «лаб 0-40». Тиймээс `lab ∈ (40, 50]` хүчинтэй мэт хүлээн авагдаж, `total_score` 100-аас давсан утга буцаана (жишээ нь `total_score(10, 50, 10, 10, 30) == 110`), энэ нь «буцаах утга ҮРГЭЛЖ 0-100» гэсэн спекийг зөрчинө.

---

## Хэсэг A — Pynguin (хайлтад суурилсан)

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60 -v 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

**Үр дүн:** 26 тест, `26 passed` (`results/pytest-pynguin.txt`).
`results/cov-pynguin.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%` — хамрагдаагүй мөр **53** (`return 70`): Pynguin `gpa ≥ 3.4` ба `credits ≥ 12` хоёулаа биелсэн, гэхдээ 100%-ийн шатанд хүрээгүй оролтыг олоогүй.
Тест ажиллуулалт бүрт тогтвортой эсэхийг 5 удаа шалгасан (5/5 ногоон).

`results/pynguin-run.txt` (`-v`)-д Pynguin assertion сонгохдоо `calc.py`-аас **230 мутант** үүсгэж, тэдгээрийн **70 нь амьд үлдсэн** гэж бичсэн — өндөр хамралттай ч assertion-ууд кодын олон өөрчлөлтийг барьж чадахгүй.

### Үүссэн тестийн ажиглалт

1. **`test_0`** — `gpa(scores=[80.84, True])` → `assert var_71 == pytest.approx(1.5, ...)`. `True`-г 1 оноо (F=0) гэж, 80.84-ийг B=3 гэж тооцсон голч. Спек «дүнгүүд» гэдэг; bool дүн биш. Assertion нь спекээс биш **кодыг ажиллуулахад одоо юу гарсныг** тэмдэглэсэн (regression маягийн).
2. **`test_19`** — `gpa(scores=(False,))` → `0.0`, дараа нь тэр `0.0`-ийг `scholarship(gpa_val=3.8, credits=303, has_violation=var_0)`-д **зөрчлийн туг** болгож өгөөд `== 100` гэж шалгана. Нэг функцийн гаралтыг нөгөөгийн утгагүй параметрт дамжуулдаг нь хайлтын явцад үүссэн дараалал; хүн ингэж бичихгүй.
3. **`test_20`** — `scholarship(4, 3.0, [])` → `50`, дараа нь тэр `50`-ийг `total_score(att=10, lab=50, quiz1=50, quiz2=50, exam=50)`-д бүгдэд нь өгч `ValueError` хүлээнэ. Сонирхолтой нь **`lab=50` — яг алдаатай муж** — дамжсан ч `quiz1=50` мужаас гадуур тул ValueError өөр шалтгаанаар гарч, алдаа далд үлдсэн.

**Хүний бичсэн тестээс ялгаа:** нэр нь `test_0..test_25`, зорилго тайлбарлагдаагүй; хувьсагч `var_38` гэх мэт; хүлээгдэж буй утга спекээс биш одоогийн гаралтаас; оролтын төрөл санамсаргүй (`bool`, `bytes`, `complex`, `lambda`, `set`); нэг тест хэд хэдэн функцийг холимог шалгана.

### Pynguin-ийн `@pytest.mark.xfail(strict=True)`

Энэ (commit хийсэн) ажиллуулалтад Pynguin xfail тест үүсгээгүй. Дахин хийхээс өмнөх эхний ажиллуулалтад иймэрхүү тест гарсан:

```python
@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = calc_.gpa(scores=b">\x08\x0e2")
    assert var_0 == pytest.approx(0.25, abs=0.01, rel=0.01)
    var_1 = object
    var_2 = calc_.total_score
    calc_.total_score(att=var_1, lab=None, quiz1=var_1, quiz2=var_2, exam=var_1)
```

`total_score(att=object, ...)` нь эхний `att < 0` шалгалтад `TypeError: '<' not supported between instances of 'type' and 'int'` өгнө. Pynguin зөвхөн хүлээгдэж буй **ValueError**-ийг `pytest.raises` болгодог; өөр төрлийн exception гарсан дуудлагыг тестээр бүхэлд нь xfail болгож тэмдэглэдэг. Энэ нь алдаа олсон гэсэн үг **биш** — спек `att`-д тоо өгнө гэж үздэг, `object` төрөл өгөх нь буруу хэрэглээ.

### Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** Pynguin-д oracle (спек) байхгүй: assertion бүр одоогийн зан төлөвийг тэмдэглэдэг тул «буруу» гэж хэлж чадахгүй. 26 тестийн аль нь ч `lab ∈ (40, 50]`-ийг бусад талбар хүчинтэй байхад өгөөгүй тул алдаатай гаралтыг «зөв» гэж хадгалсан тест үүсээгүй (`test_20` `lab=50` өгсөн ч өөр талбар ValueError үүсгэсэн). Хэрэв ийм оролт гарсан бол Pynguin `assert var == 110` гэж алдааг бетонд цутгах байсан. Хамралт 97%/96.7% гарсан нь мөр, салаа **ажилласан** гэсэн үг болохоос үр дүн **зөв** эсэхийг шалгасан гэсэн үг биш — `lab > 50` нөхцөлийн хоёр салаа хамрагдсан ч 40 ба 50 гэсэн заагийн ялгаа хэзээ ч шалгагдаагүй.

---

## Хэсэг B — Hypothesis (шинж чанарт суурилсан)

`tests_hypothesis/test_properties.py` — **20 шинж**, 5 төрөл:

| Төрөл | Шинж чанарууд |
|---|---|
| Гаралтын олонлог | `test_letter_grade_in_valid_set`, `test_scholarship_output_set` |
| Муж / инвариант | `test_gpa_in_range`, `test_scholarship_violation_is_zero`, `test_total_score_valid_is_sum_in_0_100` |
| Алдааны гэрээ | `test_letter_grade_rejects_out_of_range`, `test_gpa_empty_raises`, `test_scholarship_rejects_bad_gpa`, `test_scholarship_rejects_negative_credits`, `test_total_score_rejects_bad_{att,lab,quiz1,quiz2,exam}`, `test_total_score_rejects_negative_lab` |
| Метаморф | `test_gpa_permutation_invariant`, `test_gpa_duplicate_invariant` |
| Монотон | `test_letter_grade_monotonic`, `test_scholarship_monotonic_in_gpa`, `test_total_score_monotonic` |

**total_score-ийн алдааны гэрээ талбар бүрд:** `total_kwargs_with_bad(field)` нь НЭГ талбарыг спекийн мужаас гадуур (доод заагаас бага БА дээд заагаас их талаас, бүхэл ба бутархай утгаар), бусад дөрвийг спекийн мужид үүсгэнэ. Дээд талын стратеги заагаас шууд эхэлдэг тул Hypothesis заагийн яг дэргэдэх утгыг эрт туршина.

### Унасан гаралт ба хумисан сөрөг жишээ (`results/hypothesis-bug.txt`)

```text
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_rejects_bad_lab(
E           # The test always failed when commented parts were varied together.
E           kw={
E               'att': 0,  # or any other generated value
E               'lab': 41,
E               'quiz1': 0,  # or any other generated value
E               'quiz2': 0,  # or any other generated value
E               'exam': 0,  # or any other generated value
E           },
E       )
E       Explanation:
E           These lines were always and only run by failing test cases:
E               /home/lenovo/lab13/lab13-autogen/calc.py:64
FAILED tests_hypothesis/test_properties.py::test_total_score_rejects_bad_lab
========================= 1 failed, 19 passed in 1.44s =========================
```

**Спекитэй харьцуулалт:** спекээр лаб `0-40`, мужаас гадуур бол `ValueError`. `lab=41` спекийн гадна ч код `lab > 50` гэж шалгадаг тул алдаа өгөхгүй, `41`-ийг буцаана. Hypothesis-ийн хумилт `lab`-ийг дээд заагаас гарах **хамгийн бага бүхэл** утга 41 хүртэл, бусдыг 0 хүртэл багасгасан; «or any other generated value» нь бусад талбар алдаанд нөлөөгүйг харуулна. `Explanation` хэсэг зөвхөн унасан тохиолдлууд `calc.py:64` (`return`) мөрөнд хүрснийг заасан — өөрөөр хэлбэл мөр 63-ын шалгалтыг «давж» гарсан.

`test_total_score_valid_is_sum_in_0_100` («буцаах утга 0–100») ногоон хэвээр: оролтыг спекийн мужид (`lab ≤ 40`) үүсгэсэн тул алдаатай муж руу хэзээ ч ордоггүй. **Шинж ногоон байгаа нь алдаагүйн баталгаа биш.**

### Сөрөг жишээг тогтоосон

```python
@pytest.mark.xfail(strict=True, reason="calc.py:63 нь lab > 50 гэж шалгадаг (спек: 0-40) — ...")
@example(kw={"att": 0, "lab": 41, "quiz1": 0, "quiz2": 0, "exam": 0})  # Hypothesis-ийн хумисан сөрөг жишээ
@given(kw=total_kwargs_with_bad("lab"))
def test_total_score_rejects_bad_lab(kw): ...
```

`@example` нь `.hypothesis/` (gitignore-д) хоосон шинэ clone дээр ч сөрөг жишээг заавал ажиллуулна; `strict=True` нь алдаа засагдвал XPASS → улаан болгоно. xfail тест анхны сөрөг жишээн дээр зогсдог тул `lab`-ийн доод заагийг `test_total_score_rejects_negative_lab`-аар тусад нь баталгаажуулсан.

**Үр дүн:** `19 passed, 1 xfailed` (`results/pytest-hypothesis.txt`). `results/cov-hypothesis.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%`

---

## Хэсэг C — LLM: хоёр AI-гийн уралдаан

| | AI 1 | AI 2 |
|---|---|---|
| Туслах / загвар | Claude Opus 5.5 (claude.ai) | ChatGPT — GPT-6 (OpenAI reasoning model) |
| Prompt | `prompts/ai1.md` | `prompts/ai2.md` |
| Тест (эхний → давталтын дараа) | 40 → 44 | 63 → 141 |
| Эцсийн төлөв | 43 passed, 1 xfailed | 133 passed, 8 xfailed |

### Улаан тестийн ангилал (засварын бүртгэл)

| AI | Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|---|
| AI 1 | `test_total_score_out_of_range_raises[args3]` = `(0, 41, 0, 0, 0)` | `Failed: DID NOT RAISE <class 'ValueError'>` — `tests_ai1/test_calc.py:85` (`pytest-ai1-before.txt`) | **Код** — спек лаб 0-40, `calc.py:63` нь `> 50` | Устгаагүй; `pytest.param(..., marks=xfail(strict=True))`, id `lab-41-hidden-bug` |
| AI 2 | Файл бүхэлдээ (collection) | `ModuleNotFoundError: No module named 'lab13'` — `tests_ai2/test_calc.py:4` (`pytest-ai2-raw.txt`) | **AI** — байхгүй модуль зохиосон (hallucination) | Засав: `from calc import ...` |
| AI 2 | `test_total_score_invalid_inputs[5-41-5-5-15]` | `Failed: DID NOT RAISE` — `:160` (`pytest-ai2-before.txt`) | **Код** | Устгаагүй; `pytest.param(..., xfail(strict=True))`, id `lab-41-hidden-bug` |
| AI 2 | `test_total_score_lab_maximum_is_40` | `Failed: DID NOT RAISE` — `:174` (`pytest-ai2-before.txt`) | **Код** | Устгаагүй; `@pytest.mark.xfail(strict=True)` |
| AI 2 (давталт) | `test_gpa_duplicate_scores_do_not_change_average` | `assert 3.6666666666666665 == 3.5 ± 3.5e-06` — `:252` (`pytest-ai2-iter-raw.txt`) | **AI** — буруу инвариант: зөвхөн 90-ийг давхардуулахад голч өөрчлөгдөнө | Засав: `gpa([90, 80, 90, 80]) == gpa([90, 80])` (жагсаалтыг бүтнээр нь давхардуулах) |
| AI 2 (давталт) | `test_lab_valid_boundary_values[0.01]` | `assert 30.009999999999998 == (30 + 0.01)` — `:348` (`pytest-ai2-iter-raw.txt`) | **AI** — бутархай тоог `==`-аар харьцуулсан | Засав: `pytest.approx(30 + lab)` |
| AI 2 (давталт) | `test_lab_above_40_must_raise_error[40.01, 41, 45, 49.99, 50]` (5) | `Failed: DID NOT RAISE` — `:338` (`pytest-ai2-iter-raw.txt`) | **Код** | Устгаагүй; `@pytest.mark.xfail(strict=True)` |
| AI 2 (давталт) | `test_total_score_rejects_just_outside_limits[5-40.01-5-5-15]` | `Failed: DID NOT RAISE` — `:410` (`pytest-ai2-iter-raw.txt`) | **Код** | Устгаагүй; `pytest.param(..., xfail(strict=True))`, id `lab-40.01-hidden-bug` |

AI 1-ийн багцад hallucination гараагүй. AI 2-т 3 hallucination (модулийн нэр, буруу инвариант, float `==`) ба кодын алдааг барьсан 8 тест гарсан.

### Хамралтаар давталт

| | Өмнө | Missing | Дараа |
|---|---|---|---|
| AI 1 | Line 38/39 = 97.4%, Branch 29/30 = 96.7% (`cov-ai1-before.json`) | `41` (`gpa([])` → ValueError) | Line 39/39 = 100.0%, Branch 30/30 = 100.0% (`cov-ai1-after.json`) |
| AI 2 | Line 39/39 = 100.0%, Branch 30/30 = 100.0% (`cov-ai2-before.json`) | хоосон | Line 39/39 = 100.0%, Branch 30/30 = 100.0% (`cov-ai2-after.json`) |

AI 2-ын Missing хоосон байсан тул давталтад хамралт өсөх зай үлдээгүй; харин AI-д «хамралт дүүрсэн, зааг ба инвариантыг чангал» гэж хэлэхэд тэр `lab`-ийн 40.01…50 мужийг 6 тестээр шалгасан — хамралт өөрчлөгдөөгүй ч алдааг барих чадвар нэмэгдсэн.

### AI нуугдсан алдааг олсон уу?

**Хоёулаа олсон.** Claude эхний багцдаа `lab=41`, ChatGPT эхний багцдаа `(5, 41, 5, 5, 15)` болон `(10, 41, 10, 10, 30)` дээр ValueError хүлээсэн нь кодын `> 50`-тай зөрсөн. Энэ нь зөвхөн **спецификацийг өгсөн үед** боломжтой: AI-д кодыг л өгвөл `lab > 50` болон `"Лаб 0-40 хооронд"` мессежийн аль нь үнэн болохыг шийдэх oracle байхгүй тул хүлээлтээ кодоос «уншиж», Pynguin шиг одоогийн зан төлөвийг тэмдэглэх эрсдэлтэй. Спецификаци «лаб 0-40» гэж бичсэн тул заагийн тест (40 → OK, 41 → ValueError) автоматаар алдаатай мужид орсон. Мөн кодын доторх алдааны мессеж (`"Лаб 0-40 хооронд"`) өөрөө спектэй таарч, шалгалттайгаа зөрдөг.

---

## Харьцуулалт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|
| Pynguin | 97.4 | 96.7 | Үгүй |
| Hypothesis | 100.0 | 100.0 | Тийм (`lab=41`, хумисан сөрөг жишээ) |
| AI 1 (Claude Opus 5.5) | 100.0 | 100.0 | Тийм (`lab=41` зааг тест) |
| AI 2 (ChatGPT GPT-6) | 100.0 | 100.0 | Тийм (`lab=41`, давталтад `40.01…50`) |

Эх сурвалж: `results/cov-pynguin.json`, `results/cov-hypothesis.json`, `results/cov-ai1-after.json`, `results/cov-ai2-after.json`.
Бүх багцыг хамт ажиллуулахад: `pytest` → `221 passed, 10 xfailed`.

## Дүгнэлт

Дөрвөн багц бүгд `calc.py`-ийн мөр ба салааны 96–100%-ийг хамарсан ч нуугдсан алдааг Pynguin олоогүй, Hypothesis болон хоёр AI олсон нь хамралт өндөр байх нь алдаа олдохын баталгаа биш гэдгийг шууд харуулж байна. Лекц 9, 11-д үзсэнчлэн хамралт нь «код ажилласан эсэх»-ийг хэмждэг бол алдаа олдох нь oracle-ийн чанараас буюу тестийн хүлээлт спецификациас гарсан эсэхээс хамаардаг; Pynguin-ийн өөрийн мутацийн шинжилгээнд 230 мутантын 70 нь амьд үлдсэн нь үүнийг давхар баталж байна. Pynguin-ийн давуу тал нь хүний оролцоогүйгээр хурдан, өндөр хамралттай regression багц үүсгэдэг явдал боловч assertion нь одоогийн гаралтыг хуулдаг тул алдааг «зөв» гэж бетонд цутгах эрсдэлтэй бөгөөд хэрэгцээгүй оролт (`bool`, `bytes`, `lambda`) ихтэй тул уншихад хэцүү. Hypothesis нь оролтын өргөн орон зайг системтэй хайж, унавал хамгийн жижиг сөрөг жишээг (`lab=41`) хумиж өгдөг ч шинж чанарыг хүн спекээс зөв томъёолох ёстой: зөвхөн спекийн мужид үүсгэсэн «0–100» шинж ногоон хэвээр үлдсэн. LLM-ууд спецификацийг уншиж заагийн утга, алдааны замыг хурдан бичиж, спецээ өгсөн үед алдааг олсон боловч ChatGPT байхгүй модуль импортолж, буруу инвариант ба бутархай тооны `==` харьцуулалт бичсэн тул улаан тест бүрийг хүн спектэй тулгаж ангилах шаардлагатай. Хамралтын мэдээллийг AI-д буцааж өгөх давталт AI 1-ийн дутуу мөрийг (`gpa([])`) нөхөж, AI 2-т хамралт өсөхгүй ч алдааны мужийг илүү нягт шалгуулсан. Тиймээс баримтжуулаагүй legacy кодыг refactor хийхийн өмнө Pynguin-оор regression сүлжээ татах, тооцоолол, парсер, санхүү зэрэг инвариант ихтэй модульд Hypothesis, спецификаци тодорхой энгийн бизнес логикт LLM-ээр эхний багцаа бичүүлж хамралтаар давтах нь оновчтой. Хамгийн найдвартай нь аргуудыг хослуулах: Pynguin/LLM-ээр хамралтаа өсгөж, Hypothesis-ийн алдааны гэрээ ба инвариантаар oracle-ийг бэхжүүлж, AI-гийн гаралтыг заавал ажиллуулж шалгах.
