# AI 1 — Claude

- **Туслах:** Claude (claude.ai вэб интерфэйс)
- **Загвар:** Claude Opus 5.5
- **Огноо:** 2026-12-11
- **Өгсөн контекст:** `calc.py`-гийн бүтэн агуулга (толгойн тайлбар буюу спецификацитай нь)

## Prompt 1 — эхний багц

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.
>
> *(доор нь calc.py-г бүтнээр нь хуулж өгсөн)*

**Үр дүн:** `tests_ai1/test_calc.py` (давталтын өмнөх хэсэг) — 40 тест, 1 улаан.
Хамралт: `results/cov-ai1-before.json`, гаралт: `results/pytest-ai1-before.txt`.

## Prompt 2 — хамралтаар давталт

> pytest --cov=calc --cov-branch --cov-report=term-missing ажиллуулахад calc.py-ийн Missing багана = `41` (gpa-ийн хоосон жагсаалтын ValueError). Үүнийг хамрах тест нэм.

**Үр дүн:** `test_gpa_empty_list_raises`, `test_gpa_propagates_invalid_score` нэмэгдсэн (файлын «давталт 1» хэсэг).
Хамралт: `results/cov-ai1-after.json`, гаралт: `results/pytest-ai1-after.txt`.
