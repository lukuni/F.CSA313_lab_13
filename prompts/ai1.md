# AI 1 — Claude

- **Туслах:** Claude (claude.ai вэб интерфэйс)
- **Загвар:** Claude Opus 5.5
- **Огноо:** 2026-12-11
- **Өгсөн контекст:** лабын даалгаврын текст болон `starter.zip` (дотор нь `calc.py` спецификацитай нь). Claude `calc.py`-гийн толгойн тайлбараас (спецификаци) тест бичсэн.

## Prompt 1 — эхний багц

Лабын жишээ prompt-ын дагуу:

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.

**Үр дүн:** `tests_ai1/test_calc.py`-гийн давталтын өмнөх хэсэг — 40 тест, 1 улаан (`(0, 41, 0, 0, 0)`).
Хамралт: `results/cov-ai1-before.json` (Line 97.4%, Branch 96.7%), гаралт: `results/pytest-ai1-before.txt`.

## Prompt 2 — хамралтаар давталт

> pytest --cov=calc --cov-branch --cov-report=term-missing ажиллуулахад calc.py-ийн Missing багана = `41` (gpa-ийн хоосон жагсаалтын ValueError). Үүнийг хамрах тест нэм.

**Үр дүн:** `test_gpa_empty_list_raises`, `test_gpa_propagates_invalid_score` нэмэгдсэн (файлын «давталт 1» хэсэг); улаан тестийг `pytest.param(..., marks=xfail(strict=True))`-ээр тэмдэглэсэн.
Хамралт: `results/cov-ai1-after.json` (Line 100%, Branch 100%), гаралт: `results/pytest-ai1-after.txt`.
